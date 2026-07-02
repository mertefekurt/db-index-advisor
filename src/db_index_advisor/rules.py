from __future__ import annotations

from db_index_advisor.models import Rule

PROJECT_NAME = 'db-index-advisor'
SUMMARY = 'Review query notes for missing indexes and table-scan risks.'
SAMPLE_RISK = 'query orders where customer_id table_scan true index missing'
SAMPLE_CLEAN = 'query orders where customer_id index orders_customer_id_idx'
TEXT_FIELDS = ("text", "content", "description", "summary", "body", "notes", "message")
SUBJECT_FIELDS = ("id", "name", "path", "service", "endpoint", "field", "event")

RULES = (
    Rule(
        code='table-scan',
        severity='high',
        pattern='table_scan\\s+true',
        message='table scan detected',
        recommendation='add or verify suitable index',
    ),
    Rule(
        code='missing-index',
        severity='medium',
        pattern='index\\s+(missing|none|unknown)',
        message='index is missing',
        recommendation='create index for filter or join key',
    ),
    Rule(
        code='large-table',
        severity='low',
        pattern='rows\\s+([1-9][0-9]{6,}|millions)',
        message='large table mentioned',
        recommendation='estimate query cost',
    ),
)
