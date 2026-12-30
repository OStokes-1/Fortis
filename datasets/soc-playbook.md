# Malware Alert Playbook - Tier 1 Analyst

## Check it
• Verify the alert is legitimate and not a false positive
• Check the affected device name, user account, and timestamp
• Review the malware hash or file name from the alert
• Confirm if the malware was blocked or actually executed
• Look for any network connections or data transfers in progress

## Decide how serious it is
• **High**: Malware actually ran, data was exfiltrated, or multiple devices affected - act within 15 minutes
• **Medium**: Malware on one PC but blocked before execution - act within the hour
• **Low**: False alarm or harmless program - act by next working day

## Contain it
• Isolate the affected device from network immediately
• Block the malware hash in antivirus and firewall rules
• Disable user account if malware accessed credentials
• Monitor for any additional suspicious activity on the device
• Collect and preserve logs for investigation

## Escalate it
• **Immediately escalate** to incident responder if:
  - Alert is high severity
  - Affected system is a server
  - You are unsure of the severity level
• **Escalate medium alert** if not resolved within one hour
• Notify supervisor about any escalation

## Write it up
• Document all actions taken in the ticket
• Record the malware hash, file name, and affected systems
• Note the time of detection and resolution
• Add any relevant network connections or IP addresses
• Include screenshots of relevant alerts or logs
• Update the incident response team with status