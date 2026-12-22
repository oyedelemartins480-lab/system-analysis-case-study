# Case study: school portal course registration

A made-up system used to practise analysis. Not any real school's design.

## Requirements

- A student registers courses before the deadline, within 15 to 24 units.
- A course adviser approves or rejects the form.
- Prerequisites must have been passed.

## Context diagram

```mermaid
flowchart LR
  Student -- course choices --> P((Registration system))
  P -- status, course form --> Student
  P -- pending forms --> Adviser
  Adviser -- approve or reject --> P
  Bursary -- payment status --> P
```

## Level 1 data flow

```mermaid
flowchart TD
  S[Student] --> P1((1. Check eligibility))
  P1 <--> D1[(Results)]
  P1 --> P2((2. Build form))
  P2 <--> D2[(Courses)]
  P2 --> D3[(Registrations)]
  D3 --> P3((3. Approve))
  A[Adviser] --> P3
  P3 --> D3
```

## Entity relationship diagram

```mermaid
erDiagram
  STUDENT ||--o{ REGISTRATION : submits
  ADVISER ||--o{ REGISTRATION : reviews
  REGISTRATION ||--|{ REGISTRATION_ITEM : contains
  COURSE ||--o{ REGISTRATION_ITEM : "listed in"
  COURSE ||--o{ COURSE : requires
```
