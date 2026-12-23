# Executive summary

~ The Bank relies on models to grant credit, set prices, calculate capital, recognise credit losses and plan for stress. Models make these decisions faster and more consistent, but every model simplifies reality. A model that is badly designed, wrongly implemented, used outside its purpose or left unattended can cause losses, misstated capital or accounts, unfair outcomes for customers and supervisory measures. This is model risk.

~ This framework sets out how the Bank controls that risk. It applies to all credit risk models, from IRB rating systems to expert scorecards and vendor tools, and follows each model from the first idea to its retirement. Its main elements are:

- **Clear accountability.** Every model has a named owner. The Management Body sets the appetite for model risk, and a Model Risk Committee chaired by the Chief Risk Officer takes or prepares the key decisions.
- **Independence.** Those who validate a model did not build it, do not use it and are not paid for its results. For IRB models, validation is independent of both loan origination and the credit risk control unit.
- **Proportionality.** Each model is placed in one of three tiers by materiality and complexity. The tier determines the depth of documentation, the frequency of validation and the level of approval.
- **One lifecycle.** Seven stages, each with a defined deliverable and decision, apply to every model. No model is used before it is validated and approved to the standard of its tier.
- **Visible weaknesses.** Findings, overlays and conservatism are recorded, quantified, given a deadline and reported. They are temporary by design.
- **An aggregate view.** Residual model risk is scored per model, combined into a portfolio view, compared with the risk appetite and considered in the ICAAP.

~ The framework is built on the CRR, CRD, the RTS on IRB assessment methodology, EBA guidelines and ECB guides as they stand on 1 January 2027. Where regulation is silent, it sets a standard of its own and says so.

# Part I. Framework

## 1. Introduction

### 1.1 Purpose and objectives

This framework establishes the principles, responsibilities and minimum standards by which the Bank identifies, assesses, controls, monitors and reports model risk arising from its credit risk models. {{SCO-01, SCO-02}}

It pursues five objectives:

- to ensure that decisions based on models rest on output that is sound, understood and fit for its purpose;
- to give the Management Body and senior management a complete and honest view of the models in use and their weaknesses;
- to meet regulatory requirements consistently across models, portfolios and group entities;
- to direct scarce expert capacity to the models that matter most;
- to make remediation predictable, by linking every weakness to an owner, a deadline and a consequence.

The framework does not aim to eliminate model risk. Some uncertainty is inherent in any estimate. The aim is to know where it lies, keep it within appetite and avoid relying on a model more than its quality justifies.

### 1.2 Regulatory foundation

No single EU text prescribes a complete model risk management framework for all credit risk models. The closest is paragraph 12 of the ECB guide to internal models, which lists eight minimum components for Pillar 1 models and notes that effective model risk management is expected for all models in use. This framework takes those eight components as its backbone and applies them to every credit risk model.

| Component in the ECB guide | Where it is covered |
|---|---|
| Written policy with a model definition and an interpretation of model risk | Chapters 1 to 3 |
| Register of models | Chapter 6 |
| Identifying and mitigating measurement uncertainty and deficiencies | Chapter 14 |
| Assessment and measurement of model risk | Chapter 19 |
| Guidelines on the model lifecycle | Chapters 6 to 17 |
| Communication and reporting | Chapter 20 |
| Roles and responsibilities | Chapter 4 |
| Skills and training | Section 4.9 |

The arrangements in this framework must be comprehensive and proportionate to the nature, scale and complexity of the risks in the Bank's business model. {{SCO-03}}

### 1.3 How binding is each provision?

Every numbered paragraph is binding within the Bank. "Must", "may not" and plain statements of what a function does are obligations. "Should" marks a standard from which a unit may depart only with a documented reason accepted by the MRM function. "May" marks an option.

The line below a paragraph shows where the rule comes from. This matters when someone asks for an exception: the Bank can waive its own standards, can explain a deviation from a supervisory expectation, but cannot waive the law.

| Basis shown | Meaning | Can the Bank grant an exception? |
|---|---|---|
| Law | EU regulation, directive or delegated regulation | No |
| Supervisory expectation | EBA guidelines or ECB guides | Only with a reasoned justification that would stand up to supervisory review |
| Bank standard, or no basis shown | A choice made in this framework | Yes, under Section 22.2 |

Two further conventions apply. "Law for IRB, Bank standard for other models" means that the rule is legally binding for IRB models and that the Bank has chosen to extend it. "SI" marks expectations that the ECB addresses to significant institutions. The delegated regulation on IRB assessment and the EBA SREP guidelines are addressed to supervisors; they are cited because they show what the Bank will be assessed against.

### 1.4 Place in the policy framework

The framework is the top level of a three-level hierarchy. Lower-level documents add detail and may be stricter, but may not weaken it.

| Level | Document | Content | Approved by |
|---|---|---|---|
| 1 | Model Risk Management Framework (this document) | Principles, roles, minimum standards, appetite | Management Body |
| 2 | Standards on development, validation, data, change, overlays and third-party models | Methods, tests, thresholds, formats | Model Risk Committee; for rating systems also the bodies named in this section |
| 3 | Procedures, work instructions and templates | Step-by-step operation | Heads of function |

The Management Body must approve the strategies and policies for managing the risks to which the Bank is exposed, and review them at least every two years. {{POL-01}}

For IRB rating systems, both the Management Body (or its designated committee) and senior management must approve the policies on design, implementation, estimation, validation and use. {{POL-03}}

The framework connects to, and does not replace, the credit policy, the risk appetite framework, the data governance policy, the ICT and third-party risk policies, the accounting manual and the internal audit charter. If two documents conflict, the stricter rule applies until the MRM function has resolved the conflict.

## 2. Scope and definitions

### 2.1 Models in scope

The framework covers all credit risk models used by the Bank, whatever their origin, technology or regulatory status:

- **IRB models:** rating systems and estimates of PD, LGD and conversion factors used for own funds requirements;
- **IFRS 9 models:** models for expected credit losses, including staging, lifetime parameters and macroeconomic scenarios;
- **Scoring and decision models:** application and behavioural scores, affordability tools and automated decision engines;
- **Collateral valuation models:** statistical models used to value, revalue or monitor collateral;
- **ICAAP and stress testing models:** credit portfolio models, concentration add-ons, and models that translate scenarios into losses and capital.

Market risk, counterparty credit risk, liquidity, anti-money laundering and pricing models are outside the scope of this version. A credit risk model does not leave the scope because its output is also used for one of those purposes.

### 2.2 Entities in scope

The framework applies to the Bank and to all entities in its prudential consolidation. Subsidiaries must adopt it as binding group-wide principles. Where local law or business requires separate principles, these must be highly consistent with this framework and independently audited. Deviations are permitted only in the circumstances defined in Section 22.2. {{SCO-04}}

The Head of MRM must obtain an annual confirmation from each entity that the framework is implemented, together with a list of gaps and planned actions.

### 2.3 What is a model?

A model is any quantitative method, system or approach that turns input data into estimates used for decisions, reporting or risk measurement. It has three parts: inputs and assumptions, a processing component, and an output that carries uncertainty. {{DEF-02, DEF-03}}

The definition is deliberately broad. It includes statistical models, expert scorecards based on judgement, models bought from vendors or developed in data pools, AI systems, and overlays that materially change a model's output.

A tool is not a model if it applies fixed rules without estimation or judgement, for example a spreadsheet that calculates a loan-to-value ratio. Such tools are recorded in a separate list with an owner and basic controls on access, change and accuracy, but are not validated as models. {{DEF-04}}

The following questions help to classify borderline cases. One "yes" to questions 1 to 3, combined with "yes" to question 4, makes the method a model.

| No. | Question | Example of "yes" |
|---|---|---|
| 1 | Does the method estimate something that is not known with certainty? | Probability of default, future property value |
| 2 | Does it rely on assumptions or parameters derived from data or judgement? | Expert weights in a corporate scorecard |
| 3 | Could two competent experts reasonably build it differently? | Choice of macroeconomic scenarios |
| 4 | Is the output used for decisions, reporting or risk measurement? | Credit approval, provisions, capital |

The MRM function decides disputed cases and records the reasons. In case of doubt, the method is treated as a model. {{DEF-05}}

### 2.4 What is model risk?

The Bank uses the legal definition of the CRR for all models in scope. Model risk is the risk of loss from decisions that are principally based on the output of internal models, because of errors in their design, development, parameter estimation, implementation, use or monitoring (CRR Art. 4(1)(52b)). CRD refers to the same definition, and the CRR treats model risk as part of operational risk (CRR Art. 4(1)(52)). {{DEF-01}}

The Bank interprets "loss" broadly. It covers credit losses, misstated own funds requirements or provisions, remediation cost, supervisory measures and harm to customers that results in redress or reputational damage.

The definition points to six sources of model risk. Each is addressed by specific controls in this framework.

| Source of model risk | Typical example | Main controls |
|---|---|---|
| Design | Key risk driver omitted; wrong target variable | Development standards, conceptual validation (Chapters 9 and 10) |
| Data | Development sample does not represent the current portfolio | Data standards, representativeness tests (Chapter 8) |
| Estimation | Too few defaults for a stable estimate | Calibration tests, conservatism (Chapters 10 and 14) |
| Implementation | Production code differs from the approved specification | Reconciliation before go-live (Chapter 12) |
| Use | Score for salaried customers applied to the self-employed | Approved-use statement, use test (Chapters 11 and 12) |
| Monitoring | Deterioration noticed only after losses rise | Performance monitoring and triggers (Chapter 13) |

### 2.5 Key terms

The following terms are used throughout this framework. Regulatory terms such as PD, LGD and exposure class have the meaning given in the CRR.

| Term | Meaning |
|---|---|
| CRCU | Credit risk control unit required by the CRR for IRB rating systems |
| Deficiency | A weakness in a model, its data or its use, whether or not it is material |
| Dynamic model | A model that updates itself in production without a new development project |
| Finding | A recorded deficiency with a severity, an owner and a deadline |
| Full validation | Complete review of a model, including its concept, data, performance, implementation and use |
| Annual validation | Yearly assessment of a model's performance and continued fitness by the validation function |
| MoC | Margin of conservatism added to IRB estimates for estimation uncertainty |
| MRC | Model Risk Committee |
| MRM function | Second-line function that owns this framework and the model inventory |
| Overlay | An adjustment to a model's output that is made outside the model |
| Override | A judgement-based change to an individual rating or score |
| Permitted use | The purposes, portfolios and entities for which a model has been approved |
| Rating system | The methods, processes, controls, data and IT systems that support IRB risk assessment |
| Senior management | The persons with executive functions who are responsible for daily management |

## 3. Principles

### 3.1 Seven principles

The following principles guide every decision under this framework. They also guide cases that the detailed rules do not foresee.

| Principle | What it means in practice |
|---|---|
| 1. Every model has an owner | A model without an accountable owner may not be used. Ownership is personal, not a department name. |
| 2. Independent challenge | Nobody validates, approves or audits their own work. Challenge is documented, and so is the response to it. |
| 3. Proportionate effort | Controls follow the tier of the model, not its history, its sponsor or the effort already spent. |
| 4. Known limits | Weaknesses are written down, quantified where possible and made visible to users. |
| 5. Fix, do not compensate forever | Conservatism and overlays buy time. They do not replace remediation. |
| 6. Use as approved | A model is approved for defined uses. Any other use needs a new approval. |
| 7. Judgement stays | Model output informs decisions. It does not replace critical thinking. |

### 3.2 Model risk culture

Reporting a weakness early must never disadvantage the person who reports it. Late or incomplete disclosure of a known weakness is treated as a breach under Section 22.3.

Owners and developers are expected to state openly what a model cannot do. A development report that lists no limitations will be returned to its author.

Users must raise doubts about model output with the owner. Repeated workarounds, frequent overrides or parallel spreadsheets are signals of a model problem and must be investigated as such.

## 4. Governance and organisation

### 4.1 Governance model

The Bank uses the three lines model, but defines roles by what they must be independent of. This is necessary for IRB. The law makes the CRCU responsible for the design or selection, implementation, oversight and performance of rating systems and requires it to be independent of loan origination (CRR Art. 190(1)). IRB development therefore sits in or under the CRCU, and validation must be independent of the CRCU as well.

| Line | Role | Must be independent of |
|---|---|---|
| First | Business units and model users; owners and developers of non-IRB models | (not applicable) |
| Risk control | CRCU, including IRB development and monitoring | Loan origination and renewal |
| Second | MRM function | Model development and model use |
| Second | Validation function | Loan origination, model development and the CRCU |
| Third | Internal Audit | All of the above |

```
Management Body  (supervisory function: Risk Committee, Audit Committee)
        |
Senior management / Chief Risk Officer
        |
Model Risk Committee
        |
        +-- Model owners and users          (first line)
        +-- CRCU / IRB development          (risk control)
        +-- MRM function                    (second line)
        +-- Validation function             (second line, own reporting line)

Internal Audit reports directly to the Management Body  (third line)
```

### 4.2 Management Body

The Management Body has overall responsibility for the Bank, including its risk strategy and internal governance. It must be actively involved in the management of material risks, including the use of internal models that relate to them. {{GOV-01}}

For IRB rating systems, the Management Body or its designated committee must, together with senior management, approve all material aspects of the rating and estimation processes. Its members must have a general understanding of the rating systems and a detailed comprehension of the related management reports. {{GOV-02}}

In practice, the Management Body:

- approves this framework and the model risk appetite, and reviews both every year;
- approves material aspects of IRB rating systems, directly or through its designated committee;
- receives the half-yearly model risk report and the annual model risk assessment, and records its challenge in the minutes;
- ensures that the MRM and validation functions have adequate resources and standing;
- decides on conflicts that the Model Risk Committee cannot resolve.

The Risk Committee, composed of non-executive members, prepares the Management Body's decisions on model risk and advises it on risk appetite and strategy. {{GOV-04}}

### 4.3 Senior management

Senior management must have a good understanding of the design and operation of rating systems and must ensure on an ongoing basis that they operate properly. {{GOV-03}}

Senior management must notify the Management Body, or its designated committee, of material changes to or exceptions from established policies that will materially affect the operation of rating systems. {{POL-06}}

The Chief Risk Officer (CRO) is the senior manager accountable for this framework. The CRO chairs the Model Risk Committee, sponsors the annual model risk assessment and ensures that validation conclusions reach the Management Body unfiltered. The Chief Financial Officer (CFO) is accountable for the use of models in the financial statements.

### 4.4 Model Risk Committee

The Model Risk Committee (MRC) is the central decision-making forum for model risk below the Management Body. It approves Tier 1 models and their material changes, decides on restrictions of use, and oversees findings, overlays and aggregate model risk. {{GOV-06}}

The MRC must have a documented composition, mandate and reporting line, and its decisions must be recorded. The terms of reference are in Appendix A. {{GOV-05}}

The MRC prepares, but does not take, the decisions that the CRR reserves for the Management Body or its designated committee. An exception applies only if the Management Body has formally designated the MRC and the MRC qualifies as a committee of the Management Body. {{GOV-07}}

The Head of Validation attends every meeting. The Head of Validation does not vote on the approval of models, but any approval that departs from the validation conclusion must be reasoned in the minutes and reported to the Risk Committee.

### 4.5 Model owners, developers and users

The **model owner** is the senior person in the unit that relies most on the model. The owner:

- registers the model and keeps its inventory record correct;
- defines the business need, the intended use and the uses that are not allowed;
- ensures that development, monitoring and remediation are resourced;
- proposes the tier and requests approval;
- informs users about limitations and restrictions;
- answers for overdue findings and expired overlays.

The **developer** designs, builds, tests and documents the model, and responds to validation questions. Developers must disclose all known weaknesses, including those found in rejected alternatives.

**Users** apply the model only for its permitted uses, follow the override rules and report unexpected results within five working days.

### 4.6 Credit risk control unit

The Bank must maintain a CRCU that is independent of the staff and managers who originate or renew exposures and that reports directly to senior management. {{GOV-08}}

The CRCU has a written mandate that covers all tasks listed in CRR Art. 190(2) and names the unit responsible for each. The mandate is reviewed every year. {{GOV-09}}

The CRCU is the owner of all IRB rating systems unless the MRC decides otherwise. It monitors them, produces reports on their output, and reports to senior management on performance, areas that need improvement and progress on known deficiencies.

### 4.7 MRM function

The MRM function owns this framework, the model inventory, the tiering process, the findings register and aggregate model risk reporting. It does not develop models. {{GOV-12}}

As part of the risk management function, it keeps the Management Body informed about the assumptions used in risk models and their potential shortcomings. {{GOV-13}}

The Head of MRM reports to the CRO and has direct access to the Chair of the Risk Committee. The Head of MRM may:

- require any unit to provide information about a method or tool;
- classify a method as a model;
- raise a finding;
- propose to the MRC that the use of a model be restricted or suspended. In urgent cases, the CRO may impose a restriction at once and inform the MRC within five working days.

### 4.8 Validation function

The validation function gives an independent opinion on whether each model is fit for its permitted use. It is independent of loan origination and model development. Its staff are different from those of the CRCU, and it reports directly to senior management. {{IND-01}}

Internal control functions must be independent of operational functions and have sufficient authority, stature, resources and access to the Management Body. Their staff do not perform the activities they control, are organisationally separate from them, and are not paid according to the performance of those activities. {{GOV-10, GOV-11}}

The Bank can organise independence in one of three ways. The choice depends on size and complexity. {{IND-02}}

| Option | Arrangement | Suitable for |
|---|---|---|
| A | Two separate units that report to different members of senior management | Large and complex institutions; the Bank's standard |
| B | Two separate units that report to the same member of senior management | Institutions of medium size or complexity, with additional safeguards |
| C | Separate staff within one unit | Small entities that are neither G-SIIs nor O-SIIs, with the strictest safeguards |

The Bank uses option A at group level. Small entities may use option C with the consent of the Head of MRM. {{IND-03}}

Under every option, the validation function must have adequate resources, including experienced and qualified staff. The pay of its staff and managers must not be linked to the performance of credit risk control or of loan origination. {{IND-04}}

Under options B and C, a documented decision process must ensure that validation conclusions, findings and recommendations are properly taken into account, and no undue influence may be exercised on them. {{IND-05}}

The same principle applies beyond IRB, with the following specific rules:

- IFRS 9 models are validated independently of development by staff with the necessary experience and expertise. {{IND-06}}
- ICAAP risk quantification methods are validated regularly and independently, but not by Internal Audit. {{IND-07}}
- For scoring, collateral valuation and stress testing models, the validator has not taken part in development and does not report to the model owner. {{IND-08}}

A validator who joins from a development team may not validate models on which they worked during the previous 24 months.

### 4.9 Skills, training and resources

The Bank defines the skills required of each stakeholder group, provides matching training, and reviews both every year. {{SKL-01}}

Internal control functions must have enough qualified staff, who receive training as necessary. {{SKL-02}}

The validation function must be able to challenge models effectively. This requires both quantitative skills and knowledge of the business and its data. {{SKL-03}}

The Management Body and senior management build and maintain their understanding through workshops or dedicated training. Receiving regular reports is not sufficient by itself. {{SKL-04}}

| Group | Minimum content | Frequency |
|---|---|---|
| Management Body | Purpose, limits and materiality of the main models; how to read validation results; challenge exercises on one real model | Yearly, half a day |
| Senior management and MRC members | As above, plus overlays, MoC, model changes and supervisory findings | Yearly, one day |
| Model owners | Responsibilities, inventory, findings, change process | On appointment, then every two years |
| Developers and validators | Methods, documentation, regulation, coding standards, explainability | At least five days a year |
| Model users | Permitted use, limitations, override rules | On first access and after material changes |

Staff who operate or use AI systems receive training that supports a sufficient level of AI literacy, taking into account their knowledge and the context of use. {{SKL-05}}

The Head of Validation and the Head of MRM each present a yearly capacity plan to the MRC. It compares the planned workload with available staff and states which work cannot be done at the required quality.

### 4.10 Escalation and conflict resolution

Disagreements are normal and show that challenge works. They must be resolved in the open and within a defined time. {{GOV-14}}

| Step | Who | Time limit |
|---|---|---|
| 1 | Owner, developer and validator discuss the point and record their positions | 10 working days |
| 2 | Heads of the units concerned, with the Head of MRM as mediator | 10 working days |
| 3 | MRC decides; the minutes record the validator's opinion | Next meeting, or 15 working days for critical matters |
| 4 | Management Body or its Risk Committee, at the request of the CRO or the Head of Validation | Next meeting |

The Head of Validation may escalate directly to the Chair of the Risk Committee at any step. Nobody may ask a validator to change a conclusion. New evidence is the only valid reason for a change, and it must be documented.

## 5. Model risk appetite

### 5.1 Setting the appetite

The Management Body sets, approves and oversees the Bank's risk strategy, risk appetite and risk management framework, which include model risk. {{APP-01}}

For rating systems, the Management Body or its designated committee takes a formal decision on the acceptable level of risk, taking the Bank's internal rating system scheme into account. {{APP-02}}

The model risk appetite consists of a qualitative statement, a limited set of quantitative indicators, and rules on what happens when a threshold is crossed. {{APP-03}}

### 5.2 Appetite statement

> **Model risk appetite statement.** The Bank accepts that models are imperfect and that some model risk is unavoidable. It has **no appetite** for using models without an owner, outside their approved purpose, or with a critical finding for which no mitigation has been approved. It has a **low appetite** for overdue validations and overdue high-severity findings. It has a **moderate appetite** for the use of overlays, provided that they are temporary, justified and approved. It limits the share of credit RWEA and expected credit losses that depends on models with high residual risk.

### 5.3 Indicators and thresholds

Thirteen key risk indicators (KRIs) translate the statement into measurable limits. They are listed in Appendix C. All thresholds in this framework are illustrative and must be calibrated to the institution that adopts it.

The MRM function calculates the KRIs every quarter. The MRC reviews the thresholds every year. A threshold may not be relaxed while it is breached, unless the Management Body approves the change.

### 5.4 Response to breaches

Each threshold has a defined response, so that a breach leads to action and not only to a report.

| Status | Meaning | Response |
|---|---|---|
| Green | Within appetite | Routine monitoring |
| Amber | Early warning | The accountable manager explains the cause and the outlook at the next MRC meeting |
| Red | Outside appetite | The accountable manager submits an action plan with dates; the MRC approves it and tracks it monthly |

A red threshold is reported to the MRC at its next meeting and to the Management Body or its Risk Committee in the next regular report. Critical breaches are escalated within five working days. A critical breach is one that involves a "no appetite" item or could materially affect reported capital or provisions. {{APP-04}}
