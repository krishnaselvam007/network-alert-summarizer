SUMMARIZE_PROMPT_TEMPLATE = '''You are a network operations assistant. Given this alarm JSON,
respond ONLY in this JSON format, no extra text:
{
  "what_happened": "...",
  "likely_impact": "...",
  "recommended_action": "...",
  "urgency": "CRITICAL | HIGH | MEDIUM | LOW"
}
Alarm:'''