from pathlib import Path


OUTPUT_DIR = Path("data/raw/policies")

POLICIES = {
    "01_employee_handbook.md": """
# Contoso Global Services
## Employee Handbook

**Document ID:** HR-HB-001  
**Version:** 2.1  
**Owner:** Human Resources  
**Review Cycle:** Annual

## 1. Purpose

This handbook provides employees with an overview of the company's
employment practices, workplace expectations, benefits, and internal
procedures.

## 2. Working Hours

Standard working hours are 40 hours per week.

Employees normally work Monday through Friday. Flexible schedules may
be agreed with the employee's manager where operational requirements
allow.

## 3. Probation

New employees normally complete a three-month probationary period.

Managers may extend probation where additional performance assessment
is required.

## 4. Professional Conduct

Employees must behave professionally, respectfully, and ethically when
interacting with colleagues, customers, suppliers, and business partners.

Harassment, discrimination, intimidation, and retaliation are prohibited.

## 5. Policy Reviews

Company employment policies are reviewed at least annually to ensure
they remain compliant with applicable laws, regulatory requirements,
business needs, and industry best practices.

## 6. Questions

Employees should contact Human Resources when they require clarification
regarding employment policies.
""",

    "02_remote_work_policy.md": """
# Contoso Global Services
## Remote Work Policy

**Document ID:** HR-RW-002  
**Version:** 3.0  
**Owner:** Human Resources

## 1. Purpose

This policy defines requirements for employees who work remotely.

## 2. Regular Remote Work

Employees may work remotely when their role is eligible and their manager
has approved the arrangement.

Remote employees remain responsible for meeting performance, security,
availability, and confidentiality requirements.

## 3. Temporary Work From Another Country

Employees who wish to temporarily work from another country must receive
written approval from their manager and Human Resources before travelling.

Temporary international remote work is normally limited to 20 working days
within a calendar year.

Approval may depend on tax, immigration, information-security, employment,
and regulatory considerations.

## 4. Security

Employees must use company-approved devices, secure internet connections,
and the corporate VPN when accessing restricted company systems remotely.

Confidential company information must not be accessed from public or
shared computers.

## 5. Equipment

Company-issued equipment remains company property and must be protected
against theft, loss, and unauthorized access.
""",

    "03_annual_leave_policy.md": """
# Contoso Global Services
## Annual Leave Policy

**Document ID:** HR-AL-003  
**Version:** 2.4  
**Owner:** Human Resources

## 1. Annual Leave Entitlement

Full-time employees receive 26 working days of paid annual leave per
calendar year.

Part-time employee entitlement is calculated proportionally.

## 2. Leave Requests

Employees should submit planned leave through the company's HR system.

Managers approve requests based on business coverage and operational
requirements.

## 3. Carry-Over

Employees are encouraged to use their annual leave during the year in
which it is earned.

A maximum of 5 unused days may normally be carried into the following
calendar year.

Additional carry-over requires approval from Human Resources.

## 4. Extended Leave

Employees requesting more than 10 consecutive working days of annual leave
should normally provide at least four weeks' notice.

## 5. Unused Leave

Unused leave is handled according to applicable employment legislation and
company policy.
""",

    "04_information_security_policy.md": """
# Contoso Global Services
## Information Security Policy

**Document ID:** SEC-IS-004  
**Version:** 4.1  
**Owner:** Information Security

## 1. Purpose

This policy establishes minimum information-security requirements for all
employees and contractors.

## 2. Authentication

Employees must use strong passwords and multi-factor authentication where
provided.

Passwords must not be shared with colleagues or external parties.

## 3. Company Devices

Only approved software may be installed on company-managed devices.

Security updates must not be intentionally disabled or delayed.

## 4. Phishing

Employees must report suspicious emails, links, attachments, or requests
for credentials to the IT Security team.

Employees should not interact with suspicious links or attachments.

## 5. Confidential Information

Confidential information must only be shared with authorized individuals
who have a legitimate business need.

## 6. Security Incidents

Lost devices, suspected account compromise, malware, and unauthorized
access must be reported immediately to the IT Service Desk or Security team.
""",

    "05_data_protection_policy.md": """
# Contoso Global Services
## Data Protection and Privacy Policy

**Document ID:** PRIV-DP-005  
**Version:** 3.2  
**Owner:** Data Protection Office

## 1. Purpose

The company processes personal data in accordance with applicable privacy
and data-protection requirements.

## 2. Data Minimization

Employees should only collect and process personal information necessary
for a legitimate business purpose.

## 3. Access

Personal information may only be accessed by employees who require it for
their assigned responsibilities.

## 4. Accidental Disclosure

If personal or customer information is accidentally sent to the wrong
recipient, the employee must immediately:

1. Notify the Data Protection Office or Security team.
2. Inform their manager.
3. Avoid attempting to conceal the incident.
4. Follow instructions regarding containment and notification.

## 5. Storage

Personal information must be stored only in approved company systems.

Employees must not copy sensitive information to unauthorized personal
storage services or devices.

## 6. Retention

Personal information must not be retained longer than required by legal,
regulatory, contractual, or legitimate business requirements.
""",

    "06_expense_travel_policy.md": """
# Contoso Global Services
## Business Travel and Expense Policy

**Document ID:** FIN-TR-006  
**Version:** 2.8  
**Owner:** Finance

## 1. Purpose

This policy explains which business travel expenses may be reimbursed.

## 2. Approval

Business travel must normally be approved before booking.

## 3. Accommodation

Employees should select reasonably priced accommodation suitable for
business travel.

## 4. Local Transportation

Public transport should normally be used where practical and safe.

Taxi or ride-hailing expenses may be reimbursed where public transport is
unavailable, travel occurs late at night, safety is a concern, or business
requirements make public transport impractical.

## 5. Meals

Reasonable meal expenses incurred during approved business travel may be
reimbursed subject to company limits.

## 6. Receipts

Employees must provide receipts for reimbursable expenses whenever receipts
are reasonably available.

## 7. Personal Expenses

Personal entertainment, fines, penalties, and unrelated personal purchases
are not reimbursable.
""",

    "07_code_of_conduct.md": """
# Contoso Global Services
## Code of Conduct

**Document ID:** GOV-CC-007  
**Version:** 2.0  
**Owner:** Ethics and Compliance

## 1. Integrity

Employees are expected to act honestly, ethically, and in the best interests
of the company and its customers.

## 2. Respectful Workplace

Discrimination, harassment, bullying, intimidation, and retaliation are
prohibited.

## 3. Conflicts of Interest

Employees must disclose actual or potential conflicts between personal
interests and company responsibilities.

## 4. Gifts

Employees must not accept gifts or benefits that could improperly influence
a business decision.

## 5. Reporting Concerns

Employees are encouraged to report suspected misconduct through their
manager, Human Resources, Compliance, or the confidential reporting channel.

Employees who raise genuine concerns in good faith must not face retaliation.
""",

    "08_workplace_safety_policy.md": """
# Contoso Global Services
## Workplace Safety Policy

**Document ID:** HSE-WS-008  
**Version:** 2.3  
**Owner:** Health and Safety

## 1. Purpose

The company aims to provide a safe and healthy working environment.

## 2. Responsibilities

Employees must follow safety procedures and report hazards promptly.

## 3. Accidents

Workplace accidents and injuries must be reported to the employee's manager
and the Health and Safety team as soon as possible.

## 4. Emergency Procedures

Employees must follow evacuation instructions and emergency procedures
applicable to their workplace.

## 5. Equipment

Employees must not operate equipment for which they have not received the
required training or authorization.

## 6. Remote Working Safety

Remote workers are responsible for maintaining a reasonably safe working
environment and reporting work-related injuries according to company
procedures.
""",
}


def generate_documents() -> None:
    """Create the synthetic enterprise policy knowledge base."""

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    for filename, content in POLICIES.items():
        path = OUTPUT_DIR / filename
        path.write_text(content.strip() + "\n", encoding="utf-8")
        print(f"Created: {path}")

    print(f"\nSuccessfully created {len(POLICIES)} policy documents.")


if __name__ == "__main__":
    generate_documents()