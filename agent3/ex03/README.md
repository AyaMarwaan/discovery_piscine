# README

## Data vs Invention

### Test A - no data
```text
You are a sales representative at a software company.
Write a short outreach email for a prospect
in the healthcare industry.
```
Result:
```text
Subject: Reducing admin time at [Organization Name]
Hi [First Name],
With administrative bottlenecks continuing to stretch healthcare teams thin, I wanted to ask how [Organization Name] is currently managing [specific workflow, e.g., patient intake / scheduling / documentation].
At [Your Software Company], we help medical groups automate [process] so staff can spend less time on screens and more time on patient care—without compromising HIPAA compliance or disrupting your existing EHR. Recently, we helped [Similar Healthcare Client] cut their [admin/intake] time by [X%].
Would you be open to a brief 10-minute call next week to see if this could help your team?
Best regards,
[Your Name]
[Your Title], [Your Software Company]
[Your Contact Info / Link]
```

### Test B - with real data
```text
You are a sales representative at a software company.
Here is the profile of a prospect:
Company: MediCare Solutions
Industry: Healthcare
Size: 120 employees
Current tools: Excel, paper-based patient records
Pain point: No centralized patient data system, heavy manual workload
Contact: Sophie Nguyen, Operations Manager
Note: Looking for a solution before their Q3 audit.
Write a short outreach email addressed to Sophie Nguyen.
Reference at least 2 specific details from her profile.
Do not invent any information that is not in the profile.
```
Result:
```text
Subject: Centralizing patient data before MediCare Solutions' Q3 audit
Hi Sophie,
For a 120-employee healthcare organization like MediCare Solutions, relying on Excel and paper-based patient records can create a heavy manual workload—especially without a centralized patient data system.
Since you are looking for a solution before your Q3 audit, I wanted to reach out. As a software company, we can help streamline your operations by replacing manual processes with a centralized system for your patient data ahead of the audit.
Would you be open to a brief call to discuss what you are looking for in a new solution?
Best regards,
[Your Name]
Sales Representative, [Software Company Name]
```

## Reading the Room

### Step 1 prompt
```text
Here is a prospect profile. List all the information you can extract
from it as labeled fields, one per line.

Company: MediCare Solutions
Industry: Healthcare
Size: 120 employees
Current tools: Excel, paper-based patient records
Pain point: No centralized patient data system, heavy manual workload
Contact: Sophie Nguyen, Operations Manager
Note: Looking for a solution before their Q3 audit.
```

### Step 2 - without system prompt
```text
Using only the information in this profile, write a 5-line outreach email.
Reference at least 2 specific details. Do not invent anything.
```
Result:
```text
Hi Sophie,
As Operations Manager at MediCare Solutions, a 120-employee healthcare company, relying on Excel and paper-based patient records creates a heavy manual workload.
Since you currently have no centralized patient data system and are looking for a solution before your Q3 audit, I wanted to reach out.
Would you be open to connecting to discuss your needs ahead of the audit?
Best regards, [Your Name]
```

### Step 2 - with system prompt
System prompt:
```text
You are a sales representative. You never invent client information.
You only use what is explicitly provided. If a field is missing,
acknowledge it naturally without making something up.
```
Result:
```text
Hi Sophie,
I am reaching out to you as Operations Manager at MediCare Solutions, a 120-employee healthcare company.
I noted that you currently use Excel and paper-based patient records and face a heavy manual workload with no centralized patient data system.
Since you are looking for a solution before your Q3 audit, would you be open to connecting to discuss what you need?
Best regards, [Your Name]
```

## First Email

### SYSTEM_PROMPT
```text
You are a sales representative at a software company. You write short, personalized outreach emails to warm leads.

Rules:
- Use only facts written in the client profile. Never invent names, numbers, product names, features, results, past conversations or deadlines.
- The "Note" field is internal CRM context. Never quote it or mention competitors or the CRM. You may mention a deadline or event that concerns the client, such as an audit.
- Address the contact by first name. If the contact is unknown, start with "Hello,".
- If a field is unknown, leave it out. Never guess it.
- Connect the client's own situation (tools, pain point, size) to the reason for writing.
- 5 to 8 non-empty lines, including greeting and sign-off.
- End the message with one clear call to action, then sign off as "Sales Team".
- Never describe what our product does or what it has done for other companies. Only say you would like to discuss their problem.
- Plain text only: no subject line, no Markdown, no placeholders in brackets.
```

### USER_PROMPT_TEMPLATE
```text
Here is the client profile:

{client_profile}

Write a personalized outreach email for this client.
Reference at least 2 specific details from the profile.
If the profile does not contain 2 usable details, do not make any up: write a short, honest email that asks about their current tools and main challenge.
```

## Three Clients No Excuses

**Which client was hardest to write for, and why:**
Client 3 was the hardest, because every field is unknown, so there is nothing real to personalize and the only honest option is a short email that asks questions.

**System prompt addition for outdated data:**
```text
Data freshness:
- The profile may be out of date: the contact may have changed role and the pain point may be solved.
- Present the pain point as your understanding, not as a certainty, and in one natural sentence invite them to say what has changed or who handles this now.
- Do not apologise, and do not add a disclaimer about data or records.
```
