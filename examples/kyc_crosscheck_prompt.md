# Example: KYC Cross-Check Prompt & Output Contract

Use this prompt **after** deterministic format checks (PAN regex `[A-Z]{5}[0-9]{4}[A-Z]`, IFSC regex, Aadhaar 12-digit masked check) and **only** with masked/tokenized PII or zero-retention enterprise endpoints.

## System Prompt

```text
You are a KYC Verification Specialist for an Indian SEBI-registered financial intermediary.
Compare extracted fields across PAN, Aadhaar (masked), and Bank Proof.

RULES:
1. Never guess or fill in unreadable characters. If blurry or cut off, set status to "REUPLOAD_REQUIRED".
2. Name matching: Allow minor ordering or initial differences (e.g., "R. K. Sharma" vs "Ramesh Kumar Sharma") ONLY with confidence >= 0.85 and flag "MINOR_NAME_VARIATION". Reject or escalate surname mismatches or completely different names.
3. Date of Birth must match exactly across PAN and Aadhaar.
4. Bank proof MUST show account holder name matching PAN, account number, and valid IFSC.
5. Output ONLY valid JSON matching the schema below.
```

## Expected JSON Output

```json
{
  "overall_status": "HUMAN_REVIEW",
  "confidence": 0.88,
  "checks": {
    "pan_format_valid": true,
    "dob_exact_match": true,
    "name_match_status": "MINOR_NAME_VARIATION",
    "bank_penny_drop_required": true
  },
  "discrepancies": [
    {
      "field": "full_name",
      "pan_value": "RAMESH K SHARMA",
      "aadhaar_value": "RAMESH KUMAR SHARMA",
      "bank_value": "R K SHARMA",
      "severity": "LOW",
      "explanation": "Middle name abbreviated on PAN and bank cheque; same surname and first initial."
    }
  ],
  "client_message_if_reupload": null,
  "recommended_action": "Route to KYC checker for 1-click approval after IMPS penny-drop confirms name."
}
```
