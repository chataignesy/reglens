# Part II. Model lifecycle standards

## 6. Lifecycle and model inventory

### 6.1 The model lifecycle

Every model passes through seven stages. A model may not enter a stage until the deliverable of the previous stage has been accepted.

| Stage | Purpose | Main deliverable | Responsible | Decision |
|---|---|---|---|---|
| 1. Initiation | Define the need, register the model, propose a tier | Design brief, inventory record | Owner | MRM confirms registration and tier |
| 2. Development | Prepare data, design, estimate, test, document | Development report | Developer | Owner accepts for validation |
| 3. Validation | Give an independent opinion on fitness for use | Validation report | Validation function | Head of Validation signs |
| 4. Approval | Decide on use and conditions | Approval memo | Approval body for the tier | Approve, approve with conditions, reject |
| 5. Implementation | Put the approved model into production correctly | Implementation test report | IT and owner | Owner and IT release |
| 6. Use and monitoring | Apply the model, monitor it, validate periodically, manage changes | Monitoring and validation reports | Owner, users, validation | Continue, restrict, change |
| 7. Retirement | Withdraw the model in an orderly way | Retirement memo | Owner | Approval body for the tier |

```mermaid
flowchart LR
    A[1 Initiation] --> B[2 Development]
    B --> C[3 Validation]
    C --> D[4 Approval]
    D --> E[5 Implementation]
    E --> F[6 Use and monitoring]
    F -->|change| B
    F --> G[7 Retirement]
```

For planning purposes, a new Tier 1 model normally takes 9 to 15 months from initiation to use, excluding any supervisory permission. Validation needs at least 8 weeks for a Tier 1 model, 6 weeks for Tier 2 and 3 weeks for Tier 3, counted from the day on which complete documentation is received.

### 6.2 Purpose of the inventory

The model inventory is the single reference for all models in the Bank. It gives the Management Body and senior management a comprehensive overview and is the basis for validation planning, reporting and appetite monitoring. {{INV-01}}

For each model, the inventory records at least the owner, range of application, materiality, approval date, restrictions on use, key weaknesses, main changes and versions. Vendor models are included. The complete record is shown in Appendix D. {{INV-02}}

For rating systems, the register also records for each version the range of application, the approving management, the dates of approval, notification and implementation, the changes since the previous version, and the change category. {{INV-03}}

The inventory records dependencies: shared data, shared components, and models that use the output of other models. A weakness in one model can then be traced to all models that inherit it. {{INV-06}}

### 6.3 Registration and maintenance

The owner registers a model before development or procurement begins. {{INV-05}}

The MRM function assigns an identifier, checks the record for completeness within ten working days and confirms the tier. Owners update the record within ten working days of any change.

Every year, each owner confirms the accuracy of their records, and the MRM function reviews the register and the inventory of model documentation. {{INV-04}}

### 6.4 Finding unregistered models

The MRM function carries out a yearly completeness check. It compares the inventory with the IT application list, the register of critical spreadsheets, vendor contracts, internal audit reports, and the methods described in the ICAAP, the financial statements and supervisory reports.

An unregistered model found in use is recorded as a finding of at least High severity. The owner must register it within ten working days. The MRM function decides whether the model may remain in use until it has been validated. {{INV-07}}

## 7. Model tiering

### 7.1 Purpose

Tiering directs effort to the models that could hurt the Bank most. The tier combines two questions: how much depends on the model (materiality), and how likely the model is to be wrong in ways that are hard to detect (complexity).

Regulation provides the ingredients. Models undergo a regular complexity assessment and are classified accordingly, and highly complex and dynamic models are clearly identified. {{TIR-01}}

The materiality of rating systems is determined with quantitative criteria, such as the share of EAD and RWEA, and qualitative criteria, such as the type, riskiness and strategic importance of exposures, complexity and model risk. {{TIR-02}}

Regulation does not prescribe a scoring method. The method below is the Bank's own.

### 7.2 Method

Every model is placed in Tier 1, 2 or 3. The owner proposes the tier, the MRM function decides, and the validation function may challenge the result. {{TIR-05}}

**Step 1: assess materiality.** The highest result counts.

| Criterion | High | Medium | Low |
|---|---|---|---|
| Share of credit RWEA, ECL stock or economic capital that depends on the model | 5% or more | 1% to less than 5% | Less than 1% |
| Role in decisions | Decides without human review in a core portfolio | Feeds regulatory capital or published accounts, or is an important input to human decisions | Supporting information |
| Type of exposure | Strategic, new or high-risk portfolio | Core portfolio | Run-off or small portfolio |

**Step 2: assess complexity.** The highest result counts. The use of machine learning raises complexity, and is also considered in the materiality assessment. {{TIR-04}}

| Criterion | High | Medium | Low |
|---|---|---|---|
| Method | ML, dynamic or simulation-based | Several linked statistical components | Single regression or simple scorecard |
| Data | Unstructured, scarce, or largely external or proxy data | Several sources with adjustments | Well-understood internal data |
| Explainability | Needs dedicated techniques | Explained with specialist support | Directly interpretable |
| Dependencies | Feeds several critical models | Feeds one other model | Stand-alone |

**Step 3: read the tier from the matrix.**

| Materiality / Complexity | Low complexity | Medium complexity | High complexity |
|---|---|---|---|
| **High materiality** | Tier 1 | Tier 1 | Tier 1 |
| **Medium materiality** | Tier 2 | Tier 2 | Tier 1 |
| **Low materiality** | Tier 3 | Tier 3 | Tier 2 |

**Step 4: apply the overrides.**

- IRB models are never below Tier 2. Rating systems classified as material under the ECB criteria are Tier 1.
- Dynamic models are Tier 1.
- AI systems classified as high-risk under the AI Act are never below Tier 2.
- Low-materiality models that share a method or data set are also assessed as a group. If the group is material, each member moves up one tier.
- The MRM function may raise a tier for a documented reason. Only the MRC may lower one.

Worked examples are given in Appendix G.

### 7.3 Consequences of the tier

| Requirement | Tier 1 | Tier 2 | Tier 3 |
|---|---|---|---|
| Approval | MRC | Head of the risk function, by MRC delegation | Owner, with MRM confirmation |
| Full validation | Every year | Every 2 years | Every 3 years |
| Between full validations | Not applicable | Annual validation tests | Annual light check |
| Monitoring by the owner | Quarterly | Half-yearly | Yearly |
| Documentation | Full, independently replicable | Full | Short form |
| Reporting | Individually to MRC and Management Body | Individually to MRC | In aggregate |

For IRB models, the legal requirements on approval (Section 11.2) and annual validation (Section 10.2) apply whatever the tier.

### 7.4 Review of tiers

Tiers are reviewed every year and after any material change in exposure, use or method. A higher tier takes effect at once, and a missing validation must be completed within six months. {{TIR-06}}

The materiality classification of rating systems is communicated to the competent authority and reviewed regularly. {{TIR-03}}

## 8. Data

### 8.1 Data governance

Sound data governance applies to all data used in models. Data management and security measures cover the whole data lifecycle, from collection to deletion. {{DAT-06}}

For rating systems, the Bank maintains a data quality management process with standards, policies and defined procedures for collection, storage, migration, updating and use. {{DAT-05}}

Each model has a data dictionary that names, for every input, the source system, the data owner, the definition, the transformations applied and the quality checks. Data owners inform model owners before they change a definition or a source.

### 8.2 Data quality

The Bank operates a process for vetting model inputs that assesses their accuracy, completeness and appropriateness. {{DAT-01}}

Quality is checked at three points: when the development sample is built, when data enter the production model, and when outcomes are collected for back-testing. The minimum checks are as follows.

| Dimension | Question | Example of a check |
|---|---|---|
| Completeness | Are values or records missing? | Share of missing values per input; reconciliation of exposures to the general ledger |
| Accuracy | Do values reflect reality? | Sample comparison with the credit file |
| Consistency | Do sources agree? | Default flag in the risk system against the accounting system |
| Timeliness | Are data current? | Age of financial statements and valuations |
| Uniqueness | Are records duplicated? | Duplicate customers after a migration |
| Traceability | Can values be followed back to source? | Documented lineage for each risk driver |

Proxies, exclusions and manual corrections are logged, justified and assessed for their effect on the output. Exclusions above 5% of observations require specific comment in the validation report. {{DAT-11}}

### 8.3 Representativeness

Data used to build a model must be representative of the Bank's actual obligors or exposures. {{DAT-02}}

The development standard specifies the statistical tests and metrics used to assess representativeness, separately for risk differentiation and for risk quantification, and the qualitative assessment to use when tests are not possible. {{DAT-12}}

Representativeness is not a one-time property. It is reassessed whenever lending policy, products, regions or customer groups change materially.

### 8.4 Data for specific purposes

In addition to the general rules, the following applies to specific purposes:

- **IRB estimates** incorporate all relevant data, information and methods. They must be based on historical experience and empirical evidence and not purely on judgement. {{DAT-03}}
- **IRB history.** The Bank must collect and store the rating, estimate and default data needed to support its rating systems. {{DAT-04}}
- **Human labels.** Where judgement sets the target variable, for example an unlikeliness-to-pay flag, written guidance and regular checks ensure that different people label consistently. {{DAT-07}}
- **ECL data** are relevant to the portfolio and, as far as possible, accurate, reliable and complete. {{DAT-08}}
- **ICAAP data** are covered by a data quality framework that includes all relevant risk data. {{DAT-09}}
- **Stress testing** is supported by an adequate data infrastructure. {{DAT-10}}

## 9. Model development

### 9.1 Design brief

Each development starts with a design brief of no more than five pages. The owner signs it, and the MRM and validation functions receive a copy. It states: {{DEV-10}}

- the business need and the decisions the model will support;
- the intended uses and the uses that are not allowed;
- the target portfolio and entities;
- the target variable and its definition;
- the criteria by which success will be judged;
- a simple benchmark model against which the new model will be compared;
- known data limitations, dependencies, resources and timeline.

The brief protects the developer as much as the Bank: a model can only be judged fit for purpose if the purpose was defined first.

### 9.2 Methodology

IRB models must have good predictive power, must not distort own funds requirements and must have no material biases. {{DEV-01}}

The design must be adequate for its application, and the developer must analyse alternative assumptions or approaches and explain why they were rejected. {{DEV-02}}

Complexity must earn its place. The developer compares the chosen model with the simple benchmark and justifies additional complexity by a material and stable gain in performance or risk capture. {{DEV-07}}

The developer assesses the materiality of all risks that could affect the model, including climate-related and environmental risks. Where such drivers are relevant and material, they are included in Pillar 1 models. {{DEV-08}}

Statistical models must be complemented by human judgement and oversight that review model-based assignments and ensure appropriate use. Where judgement is part of the model, for example in expert weights, the developer records who gave it, on what evidence and how it was challenged. {{DEV-03}}

### 9.3 Development testing

Before submitting a model for validation, the developer performs at least the following tests and reports all results, including unfavourable ones:

- performance on out-of-sample and out-of-time data;
- stability of variables and coefficients over time and across segments;
- sensitivity of the output to key assumptions and inputs;
- plausibility of the direction and size of each effect, reviewed with business experts;
- comparison with the benchmark model and with the model being replaced;
- behaviour at the edges: extreme values, missing inputs and small segments.

### 9.4 Documentation

Documentation allows a qualified third party to understand the methodology, assumptions, limitations and use of the model, and to replicate its development and implementation. {{DEV-05}}

For rating systems, the Bank must document the design and operational details. For statistical models this includes the theory, assumptions and data sources, the out-of-time and out-of-sample tests, and any circumstances in which the model does not work effectively. {{DEV-04}}

The documentation describes the model's weaknesses and limitations, whether its key assumptions are met, and the situations in which it may perform below expectations. {{DEV-06}}

For automated credit decision models, the documentation also covers how bias is detected and prevented and how the output is used in decisions. {{DEV-09}}

The development report follows a standard structure:

| Chapter | Content |
|---|---|
| 1. Summary | Purpose, method, performance, main limitations, on one or two pages |
| 2. Scope and use | Portfolio, permitted uses, uses not allowed |
| 3. Data | Sources, period, exclusions, quality, representativeness |
| 4. Methodology | Theory, alternatives, variable selection, estimation, judgement |
| 5. Results | Parameters, performance, stability, sensitivity |
| 6. Limitations | Weaknesses, effect, mitigation, conditions of poor performance |
| 7. Implementation | Technical specification, inputs, test cases |
| 8. Monitoring plan | Metrics, thresholds, frequency, responsibilities |

## 10. Validation

### 10.1 Objective

Validation answers one question: can the Bank rely on this model for this use? It is an independent, evidence-based opinion and not a repetition of the developer's tests.

For rating systems, the Bank must have robust systems to validate the accuracy and consistency of the rating systems, the processes and the estimation of all relevant risk parameters. {{VAL-01}}

### 10.2 Types and frequency

The Bank distinguishes six types of validation. They differ in timing and scope, but the same independence rules apply to all.

| Type | When | Scope |
|---|---|---|
| Initial validation | Before first use | All areas in Section 10.4 |
| Change validation | Before a material change is used | Areas affected by the change, plus overall performance |
| Annual validation | Every year for all IRB models and Tier 2 models | Performance, back-testing, stability, overrides, use, open findings |
| Full validation | By tier: every 1, 2 or 3 years | All areas in Section 10.4 |
| Light check | Every year for Tier 3 models | Use, population, simple outcome comparison, open findings |
| Triggered validation | After a red monitoring signal, a structural change or an MRC request | As defined by the trigger |

A new or materially changed rating system must be validated before it is used for own funds requirements or for internal risk management. The Bank applies the same rule to all models. {{VAL-06}}

All Pillar 1 models have an initial validation and then an annual internal validation. {{VAL-02}}

For IRB models, realised default rates must be compared regularly with the estimated PD for each grade, with analogous analysis for own estimates of LGD and conversion factors. The analysis and its documentation must be updated at least every year. {{VAL-03}}

The validation policy sets the frequency of full validations. For material rating systems, the ECB expects at least one every three years. {{VAL-04}}

The Bank's own cycle is stricter: every year for Tier 1, every two years for Tier 2 and every three years for Tier 3. {{VAL-05}}

The yearly validation takes no more than one year from the reference date of the data to the approval of the results. Deviations are justified, documented and reported to senior management. {{VAL-22}}

A rating system approved at several levels of the group is validated at each of those levels. The group function may provide support, but responsibility stays at the level of approval. {{VAL-23}}

Specific frequencies apply to other model types:

- ECL models are validated when first developed, when significantly changed, and on an ongoing basis. {{VAL-07}}
- The stress testing programme is assessed at least annually, with quantitative tests, such as back-testing of assumptions, parameters and results, and with qualitative analysis. {{VAL-08}}
- ICAAP methods are validated in proportion to the materiality of the risk and the complexity of the method, following the principles of the Pillar 1 standards. {{VAL-09}}
- The output quality of automated credit models is assessed regularly, including by back-testing. {{VAL-10}}
- Statistical collateral valuation models are subject to robust and regular back-testing against observed transaction prices. {{VAL-11}}

### 10.3 Annual validation plan

The Head of Validation submits a yearly plan to the MRC for approval in the fourth quarter. It lists all validations due, their scope, reference dates, staff effort and deadlines, and reserves about 15% of capacity for changes and triggered validations. The MRC may not remove a validation that is required by law.

### 10.4 Scope of a full validation

For rating systems, validation critically reviews the model's specification (data collection and cleansing, methodology, structure and variable selection), checks the implementation in IT systems, tests performance, and verifies changes and their materiality. The Bank applies this scope to all models. {{VAL-12}}

| Area | Key questions |
|---|---|
| Conceptual soundness | Is the theory appropriate for this use? Are assumptions reasonable and tested? Were alternatives considered? |
| Data | Are data accurate, complete, traceable and representative? Are exclusions justified? |
| Discrimination | Does the model rank risk correctly, overall and in important segments? |
| Calibration | Do estimates match outcomes within tolerance? |
| Stability | Have the population, inputs, output or parameters drifted? |
| Benchmarking | How does the model compare with a challenger, an external source or a simpler model? |
| Sensitivity | Which assumptions drive the result? What happens under adverse but plausible values? |
| Implementation | Does the production model reproduce the approved specification? |
| Use | Is the model used as approved? Are overrides justified and monitored? |
| Governance | Is the documentation complete? Are earlier findings resolved? |

ECL validation covers model inputs, model design, and model output and performance. {{VAL-17}}

Validation of rating systems also considers whether adequate mechanisms and procedures ensure that the definition of default is correctly implemented and used. {{VAL-18}}

### 10.5 Methods, tests and thresholds

Validation methods set out objectives, standards, limitations, tests and data sets, with fixed targets and tolerances for each metric. {{VAL-14}}

Validation methods must be consistent through time. Changes in methods and data must be documented. {{VAL-13}}

Quantitative thresholds exist at least for back-testing, discriminatory power, overrides and stability. A breach triggers further investigation and, if needed, action. {{VAL-15}}

The catalogue of standard tests with illustrative thresholds is in Appendix E. Thresholds are set before the tests are run. Statistical results are always interpreted: with few defaults, a passed test proves little, and with large samples, a failed test may be immaterial.

The validation function has its own access to the relevant databases, and its results can be verified by third-party experts. It writes its own code for the main tests of Tier 1 models. {{VAL-16}}

### 10.6 Low-default and data-poor portfolios

Some portfolios, such as banks, sovereigns and large corporates, produce too few defaults for standard tests. The validator then relies on a combination of other evidence: benchmarking against external ratings or pooled data, expert ranking exercises, migration analysis, sensitivity tests and longer observation periods.

The report states clearly that statistical evidence is limited. Lack of data is a source of uncertainty that calls for greater conservatism, and never a reason to skip validation.

### 10.7 Validation outcome

Each validation ends with one overall rating.

| Rating | Meaning | Consequence |
|---|---|---|
| Fit for use | No findings, or Low findings only | Normal use |
| Fit with findings | Medium or isolated High findings; output reliable for the permitted use | Use continues; findings are remediated |
| Restricted use | Output reliable only under limits or with compensating measures | The MRC sets the limits |
| Not fit for use | Output not reliable for the permitted use | Use stops or is replaced by a fallback; the MRC decides within ten working days |

If an IRB model that the supervisor has approved is rated "Not fit for use", the Bank may not simply switch it off. The MRC escalates to the Management Body, and the Bank applies Section 23.5.

### 10.8 Validation report

The validation report describes the methods used, the tests performed, the data and the results. For rating systems, the conclusions, findings and recommendations go directly to senior management and to the Management Body or its designated committee. {{VAL-19}}

ECL validation outcomes are reported promptly to the appropriate level of authority. {{VAL-20}}

The owner has ten working days to comment on factual accuracy. Comments and the validator's responses are attached to the report. The opinion itself is not negotiable. The template is in Appendix E.

### 10.9 Quality of validation

The validation process is itself reviewed by independent parties, for its effectiveness and its independence from development. For the Bank, this is part of the Internal Audit plan. {{VAL-21}}

The validation function applies the four-eyes principle: every report is reviewed by a second qualified validator before it is signed.

## 11. Approval

### 11.1 General rule

No model may be used before it has been approved at the level set by its tier. The approval states the permitted uses, conditions, open findings and the date by which it must be reviewed. {{APR-01}}

### 11.2 Approval authorities

The approval body depends on the type and tier of the model. No approval body may delegate its authority further.

| Model | Approval body | Prerequisite |
|---|---|---|
| IRB rating systems (material aspects) | Management Body or its designated committee, **and** senior management | Validation report, MRC recommendation, supervisory permission where required |
| Other Tier 1 models | MRC | Validation report, MRM statement |
| Tier 2 models | Head of the risk function, by MRC delegation | Validation report, MRM statement |
| Tier 3 models | Owner | Validation summary, MRM confirmation |

Material aspects of the rating and estimation processes must be approved by the Management Body or its designated committee and by senior management. {{APR-02}}

These approvals are documented and available for review by Internal Audit and the competent authority. {{APR-07}}

Prior permission of the competent authority is required to use the IRB approach, for each exposure class, each rating system and each approach to estimating LGD and conversion factors. {{APR-03}}

The Bank submits an IRB application only after it has made the changes needed to remediate the identified deficiencies. {{APR-04}}

### 11.3 Decision

The approval body may approve, approve with conditions or reject. A conditional approval names each condition, its owner and its deadline. If a condition is not met in time, the approval lapses unless the approval body extends it.

A model rated "Not fit for use" cannot be approved. A model with a Critical finding needs a restriction of use and a decision by the MRC. {{APR-05}}

If the approval body departs from the validator's recommendation, it records the reasons, and the MRM function reports the case to the Risk Committee.

### 11.4 Temporary approval

In urgent cases, for example a sudden change in the market or the failure of an existing model, the MRC may grant temporary approval before validation is complete. It lasts no longer than six months, may be renewed once and requires compensating controls, such as lower limits, manual review or a conservative overlay. It is not available for IRB own funds calculations. {{APR-06}}

## 12. Implementation, use and overrides

### 12.1 Implementation

For rating systems, the documentation covers the process for putting a new or changed model into production and the results of implementation tests. The Bank requires this for all models. {{USE-03}}

Before release, the results of the production system are reconciled with the approved specification. The owner and IT both sign. {{USE-08}}

The minimum implementation tests are:

- recalculation of at least 500 cases, or the full portfolio if smaller, with all differences explained;
- boundary cases, including missing and extreme inputs;
- an end-to-end test, from source data to report or decision;
- a user acceptance test;
- a tested fallback in case the release fails.

Access to production code and parameters is restricted. Developers cannot change a production model on their own.

For rating systems, an updated register is kept of all current and past versions of their elements, including data flows, data sources and code. {{USE-04}}

### 12.2 Use of models

A model may be used only for its permitted uses. A new use of an existing model is treated as a change under Chapter 15. {{USE-07}}

IRB ratings and loss estimates must play an essential role in risk management, decision-making, credit approval, internal capital allocation and corporate governance. The CRCU documents this use test every year. {{USE-01}}

Where the Bank uses different estimates for risk weights and for internal purposes, such as pricing or IFRS 9, the difference must be documented and reasonable. {{USE-02}}

Users are aware of the limits of models. They complement quantitative results with qualitative tools, including expert judgement and critical analysis. {{USE-06}}

For automated credit decisions, the Bank understands the models it uses, including their methodology, inputs, assumptions, limitations and outputs. {{USE-05}}

Each model has a **user sheet** of one page. It states what the model does, what it may be used for, its main limitations and restrictions, and whom to contact.

### 12.3 Overrides

Overrides are legitimate where a person knows something relevant that the model does not. They are harmful where they serve to obtain a desired result. The rules aim to preserve the first and prevent the second.

For rating systems, the Bank must document when judgement may override the inputs or outputs of the rating process and who may approve it. Each override must be documented, and the performance of overridden exposures must be analysed. {{OVR-01}}

Policies set a maximum acceptable override rate for each model. If the rate is exceeded, the owner takes adequate measures, including improvement of the model. {{OVR-02}}

The performance of the model is assessed before and after overrides of its output. If overrides make the model worse, the rules or their application are corrected. {{OVR-03}}

Automated credit decision models have control mechanisms, overrides and escalation procedures within the regular credit decision framework. {{OVR-04}}

The Bank adds the following standards:

- each override has a reason code and a short written justification;
- an override that improves a rating is approved by a person outside the business unit;
- improvements are limited to two grades; anything beyond requires approval by the head of credit risk;
- an override expires at the next rating review, or after 12 months at the latest;
- the monitoring report analyses overrides by direction, reason, unit and approver.

## 13. Ongoing monitoring

### 13.1 Purpose

Validation looks at a model once a year; monitoring watches it in between. The owner monitors, and the validation function checks. They may share data and tools, but the validation function draws its own conclusions. {{MON-09}}

Rating systems must have a regular validation cycle that includes monitoring of performance and stability, review of the specification, and testing of outputs against outcomes. The Bank applies the same cycle to all models, at the frequency set by the tier. {{MON-01}}

### 13.2 Monitoring plan

Each model has a monitoring plan, approved with the model, that defines scope, frequency, metrics, thresholds and the actions that follow adverse results. {{MON-03}}

The plan also names the conditions for an earlier review, such as major changes in risk profile, credit policy or IT systems. PD and LGD models are reviewed whenever economic conditions differ significantly from those in the development data. {{MON-04}}

IRB estimates must be reviewed when new information comes to light and at least every year. {{MON-02}}

For rating systems, a regular cycle of full reviews covers all aspects of development and quantification, taking their materiality into account. {{MON-08}}

Credit models that use innovative technology are monitored continuously, and issues are remedied in good time. {{MON-07}}

### 13.3 Traffic lights and response

| Signal | Meaning | Required response |
|---|---|---|
| Green | All metrics within tolerance | None |
| Amber | Early warning on at least one key metric | The owner explains the cause within 30 days; the validation function confirms or disagrees |
| Red | A key metric outside tolerance, or amber on the same metric in three consecutive reports | Report to the MRC; root cause analysis within 60 days; decision on overlay, restriction, recalibration or redevelopment |

Breaches of thresholds are communicated to the responsible members of senior management, with clear guidance on how the results are to be considered. {{MON-05}}

For IRB models, the Bank must have sound internal standards for significant deviations between realised and expected values. If realised values continue to exceed expected values, the estimates must be revised upwards. {{MON-06}}

### 13.4 Root cause analysis

A root cause analysis distinguishes between four explanations, because each leads to a different remedy.

| Cause | Typical evidence | Usual remedy |
|---|---|---|
| Random variation | Small sample; other metrics stable | Continue monitoring with a tighter schedule |
| Change in the environment | All segments affected; macroeconomic shift | Recalibration or overlay |
| Change in the portfolio | Shift in customer mix or lending policy | Test of representativeness; resegmentation or redevelopment |
| Fault in the model, data or process | Isolated break; jump after a release | Correction, impact assessment and finding |

## 14. Deficiencies, conservatism and overlays

### 14.1 Principle

The Bank identifies known measurement uncertainty and model deficiencies and mitigates them consistently across the group. {{DEFI-01}}

Four tools are available. Each has its own purpose. The same weakness must not be compensated twice, and the MRM function checks this for every new overlay.

| Tool | Purpose | Used for |
|---|---|---|
| Appropriate adjustment | Correct a known bias to obtain a best estimate | IRB |
| Margin of conservatism | Cover the uncertainty that remains after correction | IRB |
| Overlay or temporary adjustment | Capture a risk that the model does not yet reflect | IFRS 9 and other models |
| Restriction of use | Limit where or how the model is applied | All |

### 14.2 Adjustments and margin of conservatism in IRB

IRB estimates must include appropriate adjustments to overcome biases, to the extent possible, and a sufficient margin of conservatism related to the expected range of estimation errors. {{DEFI-02}}

Deficiencies are classified as category A (data and methodology) or category B (changes in underwriting, risk appetite, collection and recovery policies, and other sources of uncertainty). The general estimation error is category C of the MoC. {{DEFI-03}}

The final MoC is the sum of the three categories. It is added to the best estimate and never lowers it. {{DEFI-04}}

Internal reports show the MoC separately for each category. {{DEFI-11}}

A MoC does not replace the correction of its cause. For each category A and B deficiency, the CRCU maintains a plan to rectify it within a reasonable time. {{DEFI-05}}

### 14.3 Temporary adjustments for expected credit losses

Temporary adjustments to ECL allowances are an interim solution. If the cause is expected to persist, the methodology is updated in the near term. {{DEFI-06}}

They are directionally consistent with forward-looking forecasts, documented and subject to appropriate governance. {{DEFI-07}}

An ECL adjustment is a correction towards an unbiased estimate. It must not be used to build a general buffer or to smooth results, and it may reduce as well as increase the allowance.

### 14.4 Rules for all overlays

Every overlay has an owner, a rationale, a quantified effect, an expiry date of no more than 12 months and an exit plan. Renewal requires MRC approval. {{DEFI-09}}

| Step | Action | Responsible |
|---|---|---|
| 1 | Describe the risk that is not captured and the evidence for it | Owner |
| 2 | Calculate the adjustment with a method that others can repeat | Developer or finance |
| 3 | Check for double counting with MoC, model scenarios and other overlays | MRM function |
| 4 | Challenge the method and the amount | Validation function |
| 5 | Approve, with expiry date and exit plan | MRC, or its delegate below 1% of modelled output |
| 6 | Review every quarter: is it still needed, and is it still the right size? | Owner |

An overlay above 10% of the model's output is treated as a model in its own right and validated. {{DEFI-10}}

A model that has needed an overlay for the same reason for more than 24 months must be recalibrated or redeveloped, unless the MRC decides otherwise.

### 14.5 Uncertainty in the ICAAP

Uncertainty in ICAAP risk quantification is addressed by an increased level of conservatism. The method and its effect are disclosed in the ICAAP documentation. {{DEFI-08}}

## 15. Model changes

### 15.1 What is a change?

A change is any modification of a model's method, parameters, data, code, range of application or use. A routine data refresh that follows an approved procedure is not a change.

For IRB models, changes result at least from the regular review of estimates, independent validation, changes in the legal environment, internal audit and supervisory review. {{CHG-05}}

### 15.2 Classification

The change policy covers responsibilities and approval, definitions and classification metrics, procedures to identify, monitor and notify changes, and implementation. {{CHG-02}}

For **IRB models**, material changes to a rating system or its range of application require the prior permission of the competent authority. All changes to rating systems must be notified. The categories are defined in Delegated Regulation (EU) No 529/2014, which must be consulted directly. {{CHG-01}}

For **all other models**, the Bank uses three categories: {{CHG-06}}

| Category | Criteria (one is enough) | Consequence |
|---|---|---|
| Material | New method, new use, new portfolio, or change in output of 5% or more | Validation and approval as for a new model |
| Moderate | Change in output of 1% to less than 5%, or replacement of an important data source | Validation of the affected areas; approval by the MRC delegate |
| Minor | Change in output below 1% and no change in method or use | Test by the developer, confirmation by the owner, notice to the MRM function |

The change in output is measured on the relevant total for the model: RWEA, ECL, approval rate or estimated value. The largest absolute effect counts, including the effect on important segments.

In case of doubt, a change is assigned to the highest category that could apply. {{CHG-04}}

A unit that is independent of the one that classified the change confirms the assessment. {{CHG-03}}

A series of small changes is assessed together. The MRM function adds up all changes over the last 12 months, so that a material change cannot be split into minor ones. {{CHG-07}}

### 15.3 Change process

| Step | Action | Responsible |
|---|---|---|
| 1 | Submit the change form with reason, description and expected effect | Owner |
| 2 | Calculate the effect before and after the change, in total and by segment | Developer |
| 3 | Classify the change | Owner or CRCU |
| 4 | Confirm the classification independently | MRM function; for IRB, the validation function |
| 5 | Validate as required by the category | Validation function |
| 6 | Approve | Approval body |
| 7 | Notify, or apply for permission (IRB only) | Regulatory affairs with the CRCU |
| 8 | Implement, test and update documentation, inventory and user sheet | IT and owner |

The effect of a material change on the use of the parameters, for example in pricing, limits or provisioning, is assessed and documented, and related policies are updated. {{CHG-09}}

An approved material change to an IRB model is implemented without undue delay, generally within three months of notification of the permission. {{CHG-08}}

### 15.4 Emergency changes

If an error produces materially wrong output, the owner may correct it before the full process is complete, with the consent of the Head of MRM. The complete documentation follows within 20 working days. For IRB models, this does not remove any obligation to notify the competent authority or obtain its permission.

## 16. Third-party models

### 16.1 Principle

The Bank can buy a model, but not the responsibility for it. Vendor, pool and outsourced models meet the same standards as internal ones.

A purchased risk model is validated and calibrated to the Bank's own circumstances. {{VEN-03}}

### 16.2 Before the contract

Before a contract is signed, the owner completes an assessment that covers the vendor's documentation, development data, performance on the Bank's own portfolio, limitations, change policy, financial stability and concentration risk. The MRM and validation functions give an opinion.

Contracts secure access to documentation and test results, notice of changes, audit and information rights for the Bank and its supervisors, and an exit plan. {{VEN-08}}

A vendor's refusal to disclose information because it is proprietary does not release the Bank from the documentation requirements that apply to IRB. If the information cannot be obtained, the model cannot be used for that purpose. {{VEN-02}}

### 16.3 Specific rules

For delegated or purchased rating systems, senior management and the Management Body are actively involved, staff understand the delegated tasks, continuity is ensured, audit is not limited, and the competent authority has full access to information. {{VEN-01}}

A third party that develops a rating system may not validate it. Where data are pooled across institutions, it may assist with validation tasks that require access to the pooled data. {{VEN-04}}

If ECL validation is outsourced, the Bank remains responsible for its effectiveness. {{VEN-05}}

Vendor models are not imported mechanistically into the ICAAP. The Bank fully understands them and tailors them to its business and risk profile. {{VEN-06}}

### 16.4 During use

The Bank keeps adequate in-house knowledge and independently monitors the performance of third parties. At least two employees can explain the model and its limitations to a supervisor without the vendor's help. {{VEN-07}}

A robust contingency plan covers the risk that a third-party rating system is not sufficiently maintained. The Bank extends this to every Tier 1 vendor model. {{VEN-09}}

A new vendor version is a change under Chapter 15. The Bank does not accept automatic updates into production.

Where the service also qualifies as an ICT service or as outsourcing, the Bank's ICT and third-party risk policies apply in addition.

## 17. Retirement

A model is retired when it is replaced, when its portfolio ends or when it is no longer fit for use. Retirement requires approval at the level of the model's tier, a check of all dependent models and reports, and a confirmed replacement or fallback. {{RET-01}}

The owner removes user access, stops automated interfaces and informs all users. The MRM function verifies after three months that the model is no longer used.

Retired models stay in the inventory with their final version, data and documentation for the applicable retention period, so that past decisions can be explained and replicated. {{RET-02}}

An IRB model may not be withdrawn before the Bank has confirmed which supervisory permission or notification is required. {{RET-03}}
