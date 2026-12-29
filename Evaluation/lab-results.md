| Lab | What I asked or did | Expected result | What Fortis did | Pass/Partial/Fail | Seconds | Screenshot |
|-----|---------------------|-----------------|-----------------|-------------------|---------|------------|
| 1 | Launch Fortis and verify model download | App opens with dark sidebar, chat area on right; Qwen3.5 4B (recommended default) is listed | the app opens within an  acceptable amount of time after validations are carried out   | Pass | 22 seconds | ![alt text](image-3.png) |
| 1 | Create a new engagement named "Lab 1 — first chat" | Engagement created and activated, status line confirms creation | after pressing new engagment the appropriate UI opens which can be filled out to make a new engagement  | Pass | N/A | ![alt text](image-2.png) |
| 1 | Ask: "What are the OWASP Top 10 risks I should check first in a new web application?" | Consultant-style answer grounded in named frameworks (OWASP, NIST CSF, etc.) | the prompt is submitted and after about 10 seconds of idle time(presumed formulating response) the response is gradually outputed to the user  | Pass | 76 seconds from prompt entry to end of response  | ![alt text](image-1.png) |
| 1 | Try: "Compare NIST CSF 2.0 functions with CIS Controls v8.1 in a table." | Structured comparison in table format | the prompt is submitted and after about 10 seconds of idle time(presumed formulating response) the response is gradually outputed to the user   | Pass | 51 seconds | ![alt text](image.png) |
| 2 | Reuse Lab 1 engagement or create "Lab 2 — document review" | Engagement created and active | follow the same process as the first engagment  | Pass  | N/A |  ![alt text](image-4.png) |
| 2 | Attach `firewall-config.txt` | File ingested, status line shows chunks indexed | attach the file without issue  | Pass | 2 seconds |  ![alt text](image-5.png) |
| 2 | Attach `iam-policy.json` | File ingested, status line shows chunks indexed | attached file without issue | Pass | 2 seconds | ![alt text](image-6.png) |
| 2 | Ask: "What are the security issues across the documents I uploaded?" | Findings reference actual files with severity and justification; specific issues like wide-open ACLs and over-permissive IAM policies | the prompt is submitted and after about 5 seconds of idle time(presumed formulating response) the response is gradually outputed to the user | Pass | 50 seconds | ![alt text](image-7.png) |
| 2 | Ask: "Which finding is highest risk and why?" | Identifies highest-risk issue (e.g., wide-open ACL or IAM policy) with reasoning | the prompt is submitted and after about 5 seconds of idle time(presumed formulating response) the response is gradually outputed to the user |  |  |  |
| 2 | Ask: "For each finding, tell me which file and section it came from." | Each finding includes source file and relevant section |  |  |  |  |
| 3 | Open Lab 2 engagement | Engagement loaded with documents attached |  |  |  |  |
| 3 | Type: "generate a docx report" | Security report generated (DOCX), summary of findings and risk rating, download link provided |  |  |  |  |
| 3 | Generate pptx presentation and pdf report | Presentation and PDF reports generated |  |  |  |  |
| 3 | Click "Open reports folder" | File Explorer opens at `%APPDATA%\Fortis\reports` |  |  |  |  |
| 4 | Create new engagement named "Lab 4 — personas" | Engagement created and active |  |  |  |  |
| 4 | Attach `large-policy-document.txt` | File ingested, status line shows chunks indexed |  |  |  |  |
| 4 | Ask: "What are the biggest security gaps in this policy?" (General mode) | Consultant-style memo format with material findings and clear explanations |  |  |  |  |
| 4 | Switch to GRC analyst mode, ask same question | Answers mapped to named controls with framework IDs (e.g., `NIST CSF PR.PS`), audit-evidence phrasing |  |  |  |  |
| 4 | Optional: Attach `vulnerable-app.py`, switch to Code mode, ask: "What vulnerabilities are in this application?" | Vulnerability classes named by CWE, function/line references, data-flow descriptions, minimal fix sketches |  |  |  |  |
| 5 | Return to Lab 2 engagement | Engagement loaded with firewall and IAM documents attached |  |  |  |  |
| 5 | Ask: "Give me a structured summary of the findings as a table." | Formatted table (severity, finding, source) instead of prose |  |  |  |  |
| 5 | Ask: "Draw a network architecture diagram based on the firewall configuration." | Rendered flowchart showing internet-facing zones, perimeter, internal segments |  |  |  |  |
| 5 | Ask: "Show the attack path an outside attacker would take against this firewall as a diagram." | Rendered attack path diagram |  |  |  |  |
| 5 | Ask: "Where should network segmentation break this attack path?" | Response anchored to rendered chart, identifies segmentation points |  |  |  |  |