#!/usr/bin/env python3
"""Estimar orçamento de mensagens sem acessar contas ou enviar mensagens."""
import json
import re
import sys
from datetime import date
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP


def number(value, name):
    try:
        result = Decimal(str(value))
    except (InvalidOperation, ValueError):
        raise ValueError(f"Valor inválido: {name}")
    if not result.is_finite() or result < 0:
        raise ValueError(f"Valor deve ser finito e não negativo: {name}")
    return result


def integer(value, name, minimum=0):
    if isinstance(value, bool) or not isinstance(value, int) or value < minimum:
        raise ValueError(f"Inteiro inválido: {name}")
    return value


def count_contacts(value):
    if not isinstance(value, list):
        return integer(value, "contacts")
    canonical = set()
    for phone in value:
        digits = re.sub(r"[\s()+.-]", "", str(phone))
        if not re.fullmatch(r"[1-9]\d{7,14}", digits):
            raise ValueError("Telefone inválido; usar E.164 com código do país")
        canonical.add(digits)
    return len(canonical)


def money(value):
    return str(value.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP))


def calculate(config):
    for field in ("currency", "tariff_source", "tariff_checked_at"):
        if not str(config.get(field, "")).strip():
            raise ValueError(f"Campo obrigatório: {field}")
    date.fromisoformat(config["tariff_checked_at"])
    periods = config.get("periods")
    if not isinstance(periods, list) or not periods:
        raise ValueError("Informar períodos")
    tax = number(config.get("tax_rate", "0"), "tax_rate")
    excluded = [key for key in ("tax_rate", "provider_per_message", "provider_monthly", "operation_monthly")
                if key not in config]
    provider_unit = number(config.get("provider_per_message", "0"), "provider_per_message")
    fixed = number(config.get("provider_monthly", "0"), "provider_monthly")
    fixed += number(config.get("operation_monthly", "0"), "operation_monthly")
    first_messages = max_messages = 0
    first_cost = max_cost = Decimal("0")
    breakdown = []
    for period in periods:
        if not re.fullmatch(r"[A-Z]{2}", str(period.get("country", ""))):
            raise ValueError("Informar country com o mercado da tarifa, por exemplo BR")
        category = str(period.get("category", "")).upper()
        if category == "MARKETING":
            if config.get("allow_marketing") is not True or not str(config.get("marketing_authorization", "")).strip():
                raise ValueError("MARKETING bloqueado: falta autorização específica")
        elif category != "UTILITY":
            raise ValueError("Categoria não autorizada ou desconhecida")
        contacts = count_contacts(period["contacts"])
        attempts = integer(period["attempts"], "attempts", 1)
        occurrences = integer(period.get("events_per_month", 1), "events_per_month", 1)
        unit = number(period["unit_price"], "unit_price")
        first_count = contacts * occurrences
        max_count = first_count * attempts
        first_messages += first_count
        max_messages += max_count
        first_cost += first_count * unit
        max_cost += max_count * unit
        breakdown.append({"name": period["name"], "category": category,
                          "country": period["country"], "events_per_month": occurrences,
                          "contacts": contacts, "attempts_total": attempts,
                          "messages_first": first_count, "messages_max": max_count,
                          "meta_first": money(first_count * unit),
                          "meta_max": money(max_count * unit)})

    def scenario(messages, meta):
        provider = messages * provider_unit
        taxes = (meta + provider) * tax
        return {"messages": messages, "meta": money(meta),
                "provider_variable": money(provider), "tax_estimate": money(taxes),
                "fixed": money(fixed), "total_estimate": money(meta + provider + taxes + fixed)}

    return {"currency": config["currency"], "estimate_only": True,
            "excluded_components": excluded,
            "tariff_source": config["tariff_source"],
            "tariff_checked_at": config["tariff_checked_at"], "periods": breakdown,
            "first": scenario(first_messages, first_cost),
            "maximum": scenario(max_messages, max_cost)}


if __name__ == "__main__":
    try:
        print(json.dumps(calculate(json.load(sys.stdin)), ensure_ascii=False, indent=2))
    except (ValueError, KeyError, TypeError) as error:
        print(f"Orçamento não calculado: {error}", file=sys.stderr)
        sys.exit(1)
