# Part III. Oversight

## 18. Findings and remediation

### 18.1 One register

Findings from validation, internal audit, monitoring, self-identification and supervisors are kept in one register, managed by the MRM function. Only the function that raised a finding can close it, after checking the evidence. {{FND-05}}

Each finding states the fact, the standard that is not met, the cause, the effect on the model's output, the severity, the owner, the remediation action and the deadline. A finding without a stated effect is returned to its author.

### 18.2 Severity

The severity expresses the effect on the model's output and use, not the effort needed to solve the problem. The function that raises the finding sets it.

| Severity | Criteria | Deadline | Consequence |
|---|---|---|---|
| Critical | Output is unreliable for its use, or a legal requirement is breached with material effect | Mitigation within 1 month, solution within 6 months | Restriction or stop; decision by the MRC |
| High | Material effect on the output, or a key control is missing | 9 months | Compensating measure considered |
| Medium | Limited effect, or a partial gap in controls | 12 months | Tracked by the owner |
| Low | Improvement with little effect on the output | 18 months | Resolved with the next change |

If a deadline set by a supervisor is shorter, it prevails.

### 18.3 Remediation process

Validation results lead to measures that remedy the deficiencies, and their status is tracked. {{FND-01}}

| Step | Action | Responsible | Time limit |
|---|---|---|---|
| 1 | Record the finding and its severity | Function that raised it | 5 working days after the report |
| 2 | Submit an action plan with milestones and interim mitigation | Owner | 20 working days |
| 3 | Review and accept the plan | MRM function; the MRC for Critical and High | 10 working days |
| 4 | Implement the plan and report progress | Owner | Monthly for Critical, quarterly for others |
| 5 | Submit evidence of completion | Owner | Before the deadline |
| 6 | Verify and close, or reopen | Function that raised it | 20 working days |

The MRC decides on measures, owners and timelines for Critical and High findings. Senior management is directly involved, at least for material rating systems. {{FND-02}}

For IRB, the CRCU must inform senior management regularly about the performance of the rating process, areas needing improvement and the status of efforts to remedy known deficiencies. {{FND-03}}

If an ECL model significantly breaches its performance thresholds, remedial action is taken, which may include recalibration or redevelopment. {{FND-04}}

### 18.4 Overdue findings

A deadline may be extended once by the MRC, for a documented reason. A second extension raises the severity by one level. Repeatedly overdue findings are considered in the performance assessment of the responsible manager.

A risk may be accepted instead of remedied only for Low and Medium findings, for no more than 24 months, and with the approval of the MRC. Breaches of law cannot be accepted.

## 19. Measuring and aggregating model risk

### 19.1 Why measure model risk?

Individual validations say whether a model works. They do not say how much model risk the Bank carries in total, whether it is rising or where it is concentrated. The Bank therefore uses methods to assess and measure its model risk, both per model and in aggregate. {{MEA-01}}

Supervisors take a similar view. They assess how far and for which purposes the Bank uses models in decisions, the potential impact of model risk, and the soundness of controls such as the approval process, regular reviews and awareness of deficiencies. {{MEA-02}}

In the SREP, model risk of non-regulatory models, including AI and ICAAP models, is assessed under operational risk, while model risk of regulatory approved models is a sub-category of credit risk. The Bank's risk inventory follows the same split to avoid gaps and double counting. {{MEA-03}}

### 19.2 Residual risk of a single model

The MRM function scores each model at least once a year, in three steps.

**Step 1: inherent risk** follows the tier: Tier 1 is high, Tier 2 medium, Tier 3 low.

**Step 2: control effectiveness** is the weakest of five ratings.

| Dimension | Strong | Adequate | Weak |
|---|---|---|---|
| Validation outcome | Fit for use | Fit with findings | Restricted, not fit, or validation overdue by more than 6 months |
| Open findings | Low only | Medium, or High within deadline | Any Critical, or High past deadline |
| Monitoring | All green | Amber on a key metric | Red on a key metric |
| Data quality | No material issue | Known issues with mitigation | Material issue without mitigation |
| Use and overrides | As approved, overrides within 80% of the limit | Overrides between 80% and 100% of the limit | Use outside approval, or override limit breached |

A model whose validation is overdue, even by a day, cannot have strong controls.

**Step 3: residual risk** is read from the matrix.

| Inherent risk / Controls | Strong | Adequate | Weak |
|---|---|---|---|
| **High** | Medium | High | Very high |
| **Medium** | Low | Medium | High |
| **Low** | Low | Low | Medium |

The weakest dimension determines the result, because a model with excellent statistics but wrong data is still a poor model. A worked example is in Appendix G.

### 19.3 Portfolio view

The portfolio view answers three questions:

- **How much depends on weak models?** The share of credit RWEA, ECL stock and economic capital that depends on models with high or very high residual risk.
- **Where is the risk concentrated?** Shared data sources, vendors, methods and key staff that affect several models at once.
- **How does it spread?** Models that use the output of other models inherit at least the residual risk of the weakest input that is material to them.

Averages are not used, because they hide a few high-risk models behind many low-risk ones.

### 19.4 Model risk in internal capital

The Bank must have strategies and processes to assess and maintain internal capital that covers the nature and level of the risks to which it is or might be exposed. Model risk is considered in this assessment where it is material. {{MEA-04}}

Estimation error in IRB models is covered by the MoC. An additional amount in the ICAAP covers only the model risk that remains after MoC, overlays, supervisory add-ons and the output floor. {{CAP-02}}

| Step | Action |
|---|---|
| 1 | Select the models with high or very high residual risk |
| 2 | Estimate a plausible range of output with challenger models, sensitivity tests or back-testing errors |
| 3 | Translate the adverse end of the range into capital or loss |
| 4 | Deduct the amounts already covered by MoC, overlays, supervisory add-ons and the output floor |
| 5 | Add up the results, without diversification between models that share data or methods |
| 6 | Have the method validated, and present the result with its uncertainty |

Supervisors set additional own funds requirements for deficiencies in regulatory models only where this is more appropriate than other measures, and as an interim measure. If the output floor becomes binding, they review the add-on to remove any part that the floor already covers. The Bank tracks such add-ons to avoid double counting. {{CAP-01}}

The amount is an order of magnitude, not a precise measurement. Its main value lies in the discussion it prompts. Capital is never a substitute for fixing a model.

## 20. Reporting

### 20.1 Principles

Reports on model risk are timely, accurate, concise, understandable and meaningful. They state facts, say what they mean and ask for the decision that is needed. {{REP-04}}

| Report | Audience | Frequency | Content |
|---|---|---|---|
| Model risk dashboard | MRC | Quarterly | KRIs, new and changed models, validation status, findings, overlays |
| Model risk report | Management Body and its Risk Committee | Half-yearly | Position against appetite, portfolio view, all Tier 1 models, overdue actions, decisions that departed from validation advice |
| Annual model risk assessment | Management Body | Yearly | Overall opinion, validation overview, capital view, resources, plan for the next year |
| IRB management report | Management Body or designated committee, senior management | At least yearly; key elements quarterly | Content in Section 20.2 |

### 20.2 IRB reporting

IRB reporting must include at least the risk profile by grade, migration across grades, the estimated parameters per grade, and a comparison of realised and expected outcomes. It also covers stress test results. {{REP-01}}

Reports state the materiality of each rating system, its strengths and limitations, and its status in the light of validation and audit actions. {{REP-02}}

At least once a year, senior management and the Management Body receive an aggregated overview of the validation results for each rating system. {{REP-03}}

### 20.3 Other reporting duties

The overall conclusions of ICAAP validation are reported to senior management and the Management Body. {{REP-05}}

Internal control functions report major deficiencies to the Management Body in writing. The report includes the risks involved, an impact assessment, recommendations and corrective measures. {{REP-06}}

### 20.4 Illustrative dashboard

The figures below are invented and show the format only.

| Indicator | Threshold (amber / red) | Q2 | Q3 | Status | Comment |
|---|---|---|---|---|---|
| Models without an approved owner | – / 1 | 0 | 0 | Green | |
| Tier 1 and IRB validations overdue | 1 / 2 | 0 | 1 | Amber | Retail LGD, 12 days late; report expected this month |
| High findings past deadline | 5% / above 15% | 4% | 8% | Amber | Two findings, both linked to the collateral data project |
| RWEA on models with high residual risk | 10% / above 20% | 18% | 14% | Amber | Improved after redevelopment of the SME PD model |
| Net overlays as a share of modelled ECL | 5% / above 15% | 9% | 7% | Amber | Inflation overlay reduced after recalibration |
| Tier 1 models with a red signal | 1 / 2 | 1 | 0 | Green | Application score recalibrated |

> **Example of a key message.** "Model risk is within appetite but above the early-warning level in four areas. The main driver is collateral data quality, which affects three models. We ask the Committee to approve one extension of the LGD remediation deadline to 31 March and to keep the overlay unchanged until then."

## 21. Internal Audit

Internal Audit gives independent assurance on the whole framework, including the MRM and validation functions and the MRC. It does not validate models.

Internal Audit, or a comparable independent auditing unit, must review the rating systems and their operations at least every year, including the credit function and the estimation of PD, LGD, expected loss and conversion factors. {{AUD-01}}

This yearly review covers all rating systems, the credit risk control function, the credit approval process and the validation function. {{AUD-02}}

The review may take the form of a general risk assessment that determines the audit plan. Areas of high risk receive a detailed audit. All other areas receive one at least every three years. {{AUD-03}}

Internal Audit verifies the integrity of the processes that ensure the reliability of the Bank's methods, and of the assumptions and sources of information used in its internal models. {{AUD-04}}

Internal Audit is effectively separated from staff involved in the operation of models, including validation and the CRCU, and reports directly to the Management Body. {{AUD-07}}

All audit recommendations are subject to a formal follow-up procedure. {{AUD-05}}

As best practice, action plans for audit findings are approved by the Audit Committee or the appropriate level of management, and status reports are prepared at least every year. {{AUD-08}}

Internal Audit reviews this framework as a whole at least every three years. {{AUD-06}}

## 22. Administration of the framework

### 22.1 Review

This framework is reviewed every year, and earlier after a material change in regulation, business model or model landscape. The Head of MRM prepares the review, and the Management Body approves it. {{POL-02}}

The risk management framework, including this document, is independently reviewed and regularly reassessed against the risk appetite. {{POL-04}}

### 22.2 Exceptions

An exception allows a temporary departure from a Bank standard. It is approved by the MRC, limited in time to no more than 12 months and recorded in a register. The request states the reason, the risk, the compensating measures and the date of return to compliance. {{POL-05}}

No exception can be granted from a legal requirement. A departure from a supervisory expectation needs, in addition, an assessment by the Compliance function and the consent of the CRO.

### 22.3 Breaches

A breach is a departure from this framework without an approved exception, for example the use of an unapproved model or the concealment of a known weakness. Breaches are reported to the Head of MRM without delay, assessed for their effect and included in the next report to the MRC. Serious or deliberate breaches are also reported to the CRO and the Compliance function.

### 22.4 Records

Model documentation, validation reports, approvals, overlays and minutes are stored in a central repository with version control and restricted access. They are kept for as long as the model is in use and for the retention period that applies afterwards. The Bank defines this period with its legal function, taking account of data protection law.

# Part IV. Standards for specific model types

~ The lifecycle standards in Part II apply to all models. The following chapters set out what is specific to each type.

## 23. IRB models

### 23.1 Character

IRB models determine own funds requirements directly. They are the most heavily regulated models, require supervisory permission and must be used in daily risk management. The main additional controls are summarised below.

| Topic | Requirement | Section |
|---|---|---|
| Organisation | Independent CRCU; validation independent of it | 4.6, 4.8 |
| Approval | Management Body or designated committee, and senior management | 11.2 |
| Permission | Use of the approach and material changes | 11.2, 15.2 |
| Use test | Essential role in credit decisions and risk management | 12.2 |
| Annual tasks | Back-testing, review of estimates, validation, audit review | 10.2, 13.2, 21 |
| Conservatism | Adjustments and margin of conservatism by category | 14.2 |

### 23.2 Estimation standards

Detailed rules on default identification, PD and LGD calibration, downturn conditions and conversion factors are not restated here. They are found in Articles 178 to 184 of the CRR and in the EBA guidelines on PD and LGD estimation, on the definition of default and on downturn LGD. The Bank's IRB development standard (level 2) implements them.

Biases are corrected to the extent possible, and the continued adequacy of each adjustment is monitored. {{IRB-03}}

### 23.3 Definition of default

The definitions of default and loss used internally must be documented and consistent with the CRR. {{IRB-01}}

An updated register is kept of all current and past versions of the default definition, with their scope, approvals, dates and changes. {{IRB-04}}

A change in the definition of default affects every PD, LGD and ECL model that uses it. The owner of the definition therefore informs all owners of dependent models before a change is decided.

### 23.4 Stress testing of capital requirements

The Bank must regularly perform a credit risk stress test of its total capital requirements for credit risk. The scenarios must be severe but plausible and include ESG risk drivers. {{IRB-02}}

### 23.5 Non-compliance

If the Bank no longer meets the requirements for the IRB approach, it must notify the competent authority. It must then either present a plan for a timely return to compliance and carry it out, or demonstrate that the effect is immaterial. {{RET-04}}

The CRCU assesses every Critical and High finding on an IRB model for this purpose within ten working days. The Head of Regulatory Affairs and the CRO decide on the notification, and the Management Body is informed.

## 24. IFRS 9 expected credit loss models

### 24.1 Character

ECL models feed the financial statements. Their aim differs from IRB: an ECL estimate is unbiased and forward-looking, while an IRB estimate contains a margin of conservatism by design.

Allowances are appropriate, consistent with neutrality, and neither understated nor overstated. {{ECL-01}}

### 24.2 Forward-looking information

ECL estimates reflect all reasonable and supportable forward-looking information, including macroeconomic factors, using experienced credit judgement. {{ECL-02}}

The Bank can show that this information is linked to the credit risk drivers of the portfolio. {{ECL-03}}

Macroeconomic forecasts are applied consistently across portfolios whose risk drivers they affect in the same way. {{ECL-04}}

Scenarios and their weights are proposed by the economics team, challenged by the risk function and approved by a committee in which finance and risk are both represented. The same baseline is used for budgeting, ICAAP and ECL, or differences are explained.

### 24.3 Reuse of IRB parameters

IRB parameters are often a sound starting point for ECL models. If they are reused, the removal of the MoC and other regulatory adjustments is documented and validated. {{ECL-06}}

| Element | IRB | ECL | Typical bridge |
|---|---|---|---|
| Conservatism | Margin of conservatism | Unbiased | Remove MoC |
| Economic conditions | Long-run average; downturn LGD | Current and forecast conditions | Point-in-time adjustment |
| Horizon | 12 months for PD | 12 months or lifetime | Term structure |
| Discounting | Regulatory convention for LGD | Effective interest rate | Recalculate cash flows |

### 24.4 Validation focus

In addition to the risk parameters, validation tests staging criteria, scenario weights and temporary adjustments. {{ECL-05}}

- **Staging:** how many defaults come from stage 1 without passing through stage 2? How early does the transfer take place?
- **Scenarios:** how much does the allowance change if the weights move by ten percentage points?
- **Overall result:** how do past allowances compare with the losses that followed?
- **Adjustments:** are they still needed, and were earlier ones right in direction and size?

## 25. Scoring and automated credit decisions

### 25.1 Character

Scoring models affect customers directly and in large numbers. Errors spread quickly, and unfair treatment of a group of customers is a risk alongside financial loss.

Credit policies specify the use of automated models in creditworthiness assessment and set governance for their design, use and model risk. {{SCR-01}}

The Management Body sufficiently understands the use of innovative technology in credit granting, its limits and its impact. {{SCR-04}}

### 25.2 Fairness and data quality

Policies and procedures detect and prevent bias and ensure the quality of input data. {{SCR-02}}

The developer tests approval rates and error rates for relevant customer groups, as far as data protection law permits, and explains material differences. Variables that could act as substitutes for protected characteristics are examined and, where they are not justified by credit risk, removed.

### 25.3 Traceability

Inputs and outputs are traceable, auditable, robust and resilient. Each automated decision can be reconstructed later: which data, which model version, which rule, which result. {{SCR-03}}

### 25.4 Monitoring focus

Monitoring covers approval rates, override rates, performance by customer segment, and the effect of rejected applicants, whose behaviour is not observed. {{SCR-05}}

## 26. Collateral valuation models

Policies set the criteria for using advanced statistical models to value, revalue and monitor collateral. They consider the model's track record, property-specific variables, minimum available information and model uncertainty. {{COL-01}}

Models are specific to property and location at a sufficient level of detail. They are based on a sufficiently large and representative sample of observed transactions and on up-to-date, high-quality data. {{COL-02}}

The Bank understands the methodology, inputs and assumptions, keeps documentation up to date and remains responsible for the appropriateness and performance of the models. {{COL-03}}

The Bank adds three standards:

- each value comes with a confidence measure, and values below the minimum confidence are not used;
- unusual or high-value properties, and markets with few transactions, are valued by a valuer;
- the effect of a valuation error on LGD and provisions is estimated at every full validation.

## 27. ICAAP and stress testing models

### 27.1 ICAAP models

The Management Body approves the key elements of the ICAAP, including the methods for quantifying risk. {{ICP-01}}

The Bank is not expected to use quantification methods that it does not fully understand. A method that cannot be explained to the MRC is not used. {{ICP-02}}

Diversification effects are assumed prudently and disclosed transparently. At least for diversification between risk types, gross figures are reported alongside net figures. {{ICP-03}}

### 27.2 Stress testing models

The Management Body understands the stress testing programme well enough to challenge key modelling assumptions and the selection of scenarios. {{STR-03}}

When setting scenarios, the Bank is aware of the model risk involved, ensures regular expert review of assumptions and mechanics, and applies a sufficient degree of conservatism. {{STR-01}}

The assessment of the programme considers model performance, including on out-of-sample data, and the sensitivity of the results to model assumptions. {{STR-02}}

The programme is documented, including its approach, roles and processes, and an inventory of the IT applications used. {{STR-04}}

### 27.3 Validation when history gives little guidance

Severe scenarios lie outside most historical data, and high confidence levels cannot be back-tested. Validation therefore relies more on:

- sensitivity analysis of the assumptions that drive the result;
- comparison with simpler methods and with published loss experience from past crises;
- checks that results are ordered sensibly, so that a more severe scenario leads to a higher loss;
- structured challenge by experts who were not involved in the model;
- comparison of earlier projections with what happened, adjusted for the actual course of the economy.

## 28. Artificial intelligence and machine learning

### 28.1 Two separate questions

Machine learning raises two questions that must not be confused. The first is **prudential**: does the technique increase model risk? The second is **legal**: is the model an AI system, and possibly a high-risk one, under the AI Act? A model can fall under one, both or neither. The definitions also differ. The ECB guide does not treat generalised linear models, such as logistic regression, as machine learning (ECB-IM GT para. 33, footnote 35), while the AI Act has its own definition of an AI system (AIA Art. 3(1)).

### 28.2 Prudential standards for machine learning

Governance reflects the risks of machine learning in data, validation, changes and skills, in all three lines. {{MLR-01}}

- **Data.** Input data undergo additional exploratory analysis that covers formats, missing values and potential bias. {{MLR-08}}
- **Validation.** The validator challenges whether the complexity is justified, tests the robustness of results to hyperparameters and randomness, and focuses on out-of-sample and out-of-time performance. {{MLR-02}}
- **Explainability.** Techniques support plausible and intuitive estimates, are documented with their weaknesses and are adapted to each stakeholder. {{MLR-05}}
- **Replicability.** Documentation allows replication, including hyperparameters and random seeds. {{MLR-06}}
- **Overrides.** Many overrides, or an accumulation of poor justifications, are a strong sign that the design of the model is questionable. {{MLR-07}}

Moving a rating system from a largely traditional to a mostly machine-learning design is generally a material change. {{MLR-03}}

Dynamic models need a specific justification and are monitored for drift. Material changes are not implemented automatically, and small automatic changes are tracked for their cumulative effect. {{MLR-04}}

For credit risk models, the Bank permits dynamic updating in production only with the approval of the MRC and with fixed limits on how far parameters may move.

### 28.3 Classification under the AI Act

The owner, the legal function and the MRM function classify each model together and record the result in the inventory.

| Question | Consequence |
|---|---|
| 1. Is the model an AI system as defined in AIA Art. 3(1)? | If not, the AI Act requirements in this chapter do not apply. The legal assessment is recorded. |
| 2. Does it evaluate the creditworthiness of natural persons or establish their credit score? | It is listed as high-risk in Annex III, point 5(b), unless it is used to detect financial fraud. |
| 3. Does an exemption under AIA Art. 6(3) apply? | Never where the system profiles natural persons. Otherwise, the assessment is documented. |
| 4. What is the Bank's role? | It is a provider if it develops the system and puts it into service under its own name, and a deployer if it uses it. It can be both. |

Whether a simple statistical scorecard is an AI system is a legal question that this framework does not decide. Until the legal function has given its opinion, retail scoring and retail IRB models used in decisions about natural persons are treated as candidates for high-risk classification.

### 28.4 Requirements for high-risk AI systems

The following requirements apply from 2 December 2027 (AIA Art. 113(c)). The Bank prepares for them now, because models developed today will still be in use then.

**As provider:**

- Where the Bank considers a system listed in Annex III not to be high-risk, it must document this assessment before the system is put into service. {{AIR-01}}
- A risk management system must cover the whole lifecycle. It can be combined with the risk management processes required by financial services law, and this framework serves as its basis. {{AIR-02}}
- Training, validation and testing data must be relevant, sufficiently representative and, to the best extent possible, free of errors and complete. {{AIR-03}}
- The system must be transparent enough for deployers to interpret its output and must allow effective human oversight. {{AIR-04}}
- It must reach an appropriate level of accuracy, robustness and cybersecurity throughout its lifecycle. {{AIR-05}}
- For financial institutions, most of the obligation to have a quality management system is deemed to be fulfilled by complying with the governance rules of financial services law. The elements in points (g), (h) and (i) of AIA Art. 17(1) still have to be put in place separately. {{AIR-06}}

**As deployer:**

- The Bank must use the system in accordance with its instructions, assign human oversight to competent and trained people, and monitor its operation. {{AIR-07}}
- It must inform natural persons that they are subject to the use of a high-risk system that makes or assists in decisions about them. {{AIR-08}}
- It must carry out a fundamental rights impact assessment before it first uses a creditworthiness system. {{AIR-09}}
