# Requirements register

**Companion to the [Model Risk Management Framework](model-risk-management-framework.md)**

> **Disclaimer.** Personal open-source project. Not affiliated with any employer or supervisor. Not
> legal or regulatory advice. Written with AI assistance from public texts; always check the official
> texts before relying on any statement.

Rules as of 1 January 2027. Each requirement of the framework is listed once, with its type, scope and source.

| Type | Meaning | Wording |
|---|---|---|
| **Law** | EU regulation, directive or delegated regulation | "must" |
| **Expectation** | EBA guidelines or ECB guides | "should" |
| **Design** | Bank standard set by the framework; no regulation prescribes it | "will" |

- `Law (IRB); Design (other)` means that the rule binds IRB models and the framework extends it to other
  models. The sources support the IRB part only.
- `SI` marks ECB guides, which address significant institutions. LSIs can use them as good practice.
- The RTS on IRB assessment methodology and the EBA SREP guidelines tell supervisors what to verify.
- Source abbreviations are explained in Appendix J of the framework.

# Framework

## Purpose and scope

| ID | Requirement | Type | Models | Inst. | Source |
|---|---|---|---|---|---|
| SCO-01 | The institution should have a model risk management framework that lets it identify, understand and manage model risk across the group. This framework extends that expectation from Pillar 1 models to every credit risk model. | Expectation (IRB); Design (other) | All | SI | ECB-IM GT para. 12 |
| SCO-02 | The institution must have governance arrangements with clear lines of responsibility and effective processes to identify, manage, monitor and report the risks it is exposed to. Model risk is one of them. | Law | All | All | CRD Art. 74(1) |
| SCO-03 | Arrangements must be comprehensive and proportionate to the nature, scale and complexity of the institution's risks. | Law | All | All | CRD Art. 74(2) |
| SCO-04 | Group-wide principles for the model life cycle should be binding, or each entity should have its own audited and highly consistent principles. Deviations should be allowed only in defined circumstances. | Expectation (IRB); Design (other) | All | SI | ECB-IM GT para. 2; ECB-IM GT para. 3 |

## Definitions

| ID | Requirement | Type | Models | Inst. | Source |
|---|---|---|---|---|---|
| DEF-01 | The policy will use the CRR definition of model risk and apply it to all credit risk models in scope, not only to models approved for own funds requirements. | Design | All | All | — |
| DEF-02 | The written policy should define what counts as a model and give the institution's interpretation of model risk. | Expectation (IRB); Design (other) | All | SI | ECB-IM GT para. 12 |
| DEF-03 | A **model** will be any quantitative method, system or approach that turns input data into estimates used for decisions, reporting or risk measurement. This includes statistical models, expert scorecards, vendor and pool models, AI systems and material model overlays. | Design | All | All | — |
| DEF-04 | Calculators and tools that apply fixed rules without estimation or judgement will be recorded in a separate list with an owner and basic controls. They are not validated as models. | Design | All | All | — |
| DEF-05 | Disputed classifications will be decided by the MRM function and recorded with reasons. In case of doubt, the method is treated as a model. | Design | All | All | — |

## Policy and documentation hierarchy

| ID | Requirement | Type | Models | Inst. | Source |
|---|---|---|---|---|---|
| POL-01 | The management body must approve the strategies and policies for managing the risks the institution is exposed to, and review them at least every two years. | Law | All | All | CRD Art. 76(1) |
| POL-02 | This framework will be reviewed every year, and earlier after a material change in regulation, business model or model landscape. | Design | All | All | — |
| POL-03 | The management body, or its designated committee, and senior management must both approve the policies on design, estimation, validation and use of rating systems. | Law | IRB | All | CRR Art. 189(1); RTS-AM Art. 14(b) |
| POL-04 | The risk management framework should be independently reviewed and regularly reassessed against risk appetite. | Expectation | All | All | EBA-IG para. 171 |
| POL-05 | Exceptions to this framework will be time-limited, approved by the Model Risk Committee and logged. | Design | All | All | — |
| POL-06 | Senior management must notify the management body, or its designated committee, of material changes to or exceptions from established policies that materially affect rating systems. | Law | IRB | All | CRR Art. 189(2) |

## Governance and roles

### Three lines, with independence rules for IRB

| ID | Requirement | Type | Models | Inst. | Source |
|---|---|---|---|---|---|
| GOV-01 | The management body must have overall responsibility for the institution, including its risk strategy and internal governance. It must be actively involved in managing material risks and in the use of internal models relating to them. | Law | All | All | CRD Art. 88(1)(a); CRD Art. 76(2) |
| GOV-02 | The management body, or its designated committee, and senior management must approve all material aspects of the rating and estimation processes. They must have a general understanding of the rating systems and a detailed comprehension of the related management reports. | Law | IRB | All | CRR Art. 189(1) |
| GOV-03 | Senior management must have a good understanding of the design and operation of rating systems and must ensure on an ongoing basis that they operate properly. | Law | IRB | All | CRR Art. 189(2) |
| GOV-04 | A risk committee of non-executive members must be established where the institution is significant in CRD terms (size, organisation, nature and complexity). | Law | All | All | CRD Art. 76(3) |
| GOV-05 | Committees responsible for model governance should have a documented composition, mandate and reporting lines, and their decisions should be recorded. | Expectation (IRB); Design (other) | All | SI | ECB-IM GT para. 16 |
| GOV-06 | A **Model Risk Committee (MRC)**, chaired by the CRO, will approve Tier 1 models and material changes, decide on use restrictions, and oversee findings, overlays and aggregate model risk. | Design | All | All | — |
| GOV-07 | The MRC will prepare, but not take, the decisions that CRR Art. 189(1) reserves for the management body or its designated committee, unless the management body has formally designated it and it qualifies as a committee of that body. | Design | IRB | All | — |
| GOV-08 | The institution must have a credit risk control unit that is independent from the staff and managers who originate or renew exposures and that reports directly to senior management. | Law | IRB | All | CRR Art. 190(1); RTS-AM Art. 16(1) |
| GOV-09 | The CRCU should have a written mandate aligned with the tasks listed in CRR Art. 190(2). | Expectation | IRB | SI | ECB-IM CR para. 42 |
| GOV-10 | Internal control functions must be independent from operational functions, with enough authority, stature, resources and access to the management body. | Law | All | All | CRD Art. 76(5) |
| GOV-11 | Control staff should not perform the activities they control, should be organisationally separate from them, and their pay should not depend on the performance of those activities. | Expectation | All | All | EBA-IG para. 191 |
| GOV-12 | The MRM function will own this framework, the model inventory, tiering, findings tracking and aggregate reporting. It will not develop models. | Design | All | All | — |
| GOV-13 | The risk management function should keep the management body informed of the assumptions in, and potential shortcomings of, risk models. | Expectation | All | All | EBA-IG para. 206 |
| GOV-14 | Conflicts between validation, the CRCU and business units should be escalated, up to management body level if needed. | Expectation (IRB); Design (other) | All | SI | ECB-IM CR para. 58 |

### Independence of the validation function

| ID | Requirement | Type | Models | Inst. | Source |
|---|---|---|---|---|---|
| IND-01 | For rating systems, supervisors verify that validation is independent from loan origination and from model design or development, that its staff differ from both development and CRCU staff, and that it reports directly to senior management. | Law | IRB | All | RTS-AM Art. 10(1) |
| IND-02 | The institution should adopt one of three set-ups: (a) two units reporting to different members of senior management; (b) two units reporting to the same member; (c) separate staff within one unit. | Expectation (IRB); Design (other) | All | SI | ECB-IM GT para. 19 |
| IND-03 | Large and complex institutions should use the most robust set-up. Option (c) could suit small legal entities that are not G-SIIs or O-SIIs. | Expectation | IRB | SI | ECB-IM GT para. 20; ECB-IM GT para. 22 |
| IND-04 | Under every set-up, supervisors verify adequate resources and pay that is not linked to credit risk control or to originating business. | Law | IRB | All | RTS-AM Art. 10(2); RTS-AM Art. 10(3); RTS-AM Art. 10(4) |
| IND-05 | Under set-ups (b) and (c), supervisors verify that a decision process also takes validation conclusions properly into account and that no undue influence is exercised on them. | Law | IRB | All | RTS-AM Art. 10(3); RTS-AM Art. 10(4) |
| IND-06 | ECL models should be validated independently of the development process, by staff with the necessary experience and expertise. | Expectation | ECL | All | EBA-ECL para. 67(a) |
| IND-07 | ICAAP risk quantification methods should be validated regularly and independently, and not by internal audit. | Expectation | ICAAP | SI | ECB-ICAAP para. 88; ECB-ICAAP para. 89 |
| IND-08 | For other models, the validator will not have taken part in developing the model and will not report to the model owner. | Design | Scoring, Valuation, Stress | All | — |

## Model risk appetite

| ID | Requirement | Type | Models | Inst. | Source |
|---|---|---|---|---|---|
| APP-01 | The management body should set, approve and oversee the overall risk strategy, risk appetite and risk management framework. | Expectation | All | All | EBA-IG para. 23 |
| APP-02 | Supervisors verify that the management body, or its designated committee, formally approves the acceptable level of risk, taking the internal rating system scheme into account. | Law | IRB | All | RTS-AM Art. 14(d) |
| APP-03 | The risk appetite statement will include a qualitative model risk statement and a small set of quantitative limits, monitored through the key risk indicators in Appendix C. | Design | All | All | — |
| APP-04 | A breach of a red threshold will be reported to the MRC at its next meeting and to the management body or its risk committee in the next regular report. Critical breaches are escalated within five working days (*illustrative*). | Design | All | All | — |

## Skills, training and resources

| ID | Requirement | Type | Models | Inst. | Source |
|---|---|---|---|---|---|
| SKL-01 | The institution should define the skills needed by each stakeholder group, including senior management, provide matching training, and review both regularly. | Expectation (IRB); Design (other) | All | SI | ECB-IM GT para. 12 |
| SKL-02 | Internal control functions should have enough qualified staff, and training as necessary. | Expectation | All | All | EBA-IG para. 193 |
| SKL-03 | The validation function should have suitable resources and experienced, qualified staff able to challenge models effectively. | Expectation (IRB); Design (other) | All | SI | ECB-IM GT para. 24 |
| SKL-04 | The institution should show how it builds and maintains the understanding of the management body and senior management, for example through workshops or dedicated training. Reports alone should not be the only means. | Expectation | IRB | SI | ECB-IM CR para. 37; ECB-IM CR para. 38; ECB-IM CR para. 39 |
| SKL-05 | Providers and deployers of AI systems must take measures to support AI literacy among staff who operate or use them. | Law | AI | All | AIA Art. 4(1) |

# Lifecycle standards

## Model inventory

| ID | Requirement | Type | Models | Inst. | Source |
|---|---|---|---|---|---|
| INV-01 | The institution should keep a register of its internal models that gives the management body and senior management a comprehensive overview. | Expectation (IRB); Design (other) | All | SI | ECB-IM GT para. 12 |
| INV-02 | For each model the register should record at least the owner, range of application, materiality, approval date, restrictions on use, key weaknesses, main changes and versions. Vendor models should be included. | Expectation (IRB); Design (other) | All | SI | ECB-IM GT para. 6 |
| INV-03 | For rating systems, supervisors verify that the register records, per version, the range of application, approving management and relevant dates, changes since the previous version, and the change category. | Law | IRB | All | RTS-AM Art. 32(1); RTS-AM Art. 32(2) |
| INV-04 | The register and the documentation inventory should have adequate controls, including an annual review. | Expectation (IRB); Design (other) | All | SI | ECB-IM GT para. 7 |
| INV-05 | Every model will be registered before development starts. Owners confirm their entries every year. | Design | All | All | — |
| INV-06 | The register will record dependencies between models: shared data, shared components, and outputs used as inputs elsewhere. | Design | All | All | — |
| INV-07 | An unregistered model found in use will be recorded as a finding of at least High severity. | Design | All | All | — |

## Tiering

| ID | Requirement | Type | Models | Inst. | Source |
|---|---|---|---|---|---|
| TIR-01 | Each internal model should undergo a regular complexity assessment and be classified accordingly. Highly complex and dynamic models should be clearly identified. | Expectation (IRB); Design (other) | All | SI | ECB-IM GT para. 13 |
| TIR-02 | The materiality of rating systems should be determined using quantitative criteria (such as share of EAD and RWEA) and qualitative criteria (such as type, riskiness and strategic importance of exposures, complexity and model risk). | Expectation | IRB | SI | ECB-IM CR para. 23 |
| TIR-03 | The materiality classification of rating systems should be communicated to the competent authority and reviewed regularly. | Expectation | IRB | SI | ECB-IM CR para. 24 |
| TIR-04 | ML techniques should be treated as a driver of both complexity and materiality. | Expectation (IRB); Design (other) | All | SI | ECB-IM GT para. 34 |
| TIR-05 | Every model will be placed in Tier 1, 2 or 3 using the matrix and overrides in Section 7.2. The owner proposes the tier, the MRM function decides, and validation can challenge. | Design | All | All | — |
| TIR-06 | Tiers will be reviewed every year and after any material change in exposure, use or method. | Design | All | All | — |

## Data

| ID | Requirement | Type | Models | Inst. | Source |
|---|---|---|---|---|---|
| DAT-01 | The institution must have a process for vetting model inputs that assesses accuracy, completeness and appropriateness. | Law (IRB); Design (other) | All | All | CRR Art. 174(b) |
| DAT-02 | Data used to build a model must be representative of the institution's actual obligors or exposures. | Law (IRB); Design (other) | All | All | CRR Art. 174(c) |
| DAT-12 | Policies should specify the statistical tests and metrics used to assess representativeness, separately for risk differentiation and for risk quantification. | Expectation (IRB); Design (other) | All | All | EBA-PDLGD para. 17 |
| DAT-03 | Estimates must incorporate all relevant data, information and methods, and must not rest purely on judgement. | Law | IRB | All | CRR Art. 179(1)(a) |
| DAT-04 | The institution must collect and store the rating, estimate and default data needed to support its rating systems. | Law | IRB | All | CRR Art. 144(1)(d); CRR Art. 176(2); CRR Art. 176(5) |
| DAT-05 | Supervisors verify that a data quality management process exists, with standards, policies and defined procedures. | Law | IRB | All | RTS-AM Art. 73(2) |
| DAT-06 | Sound data governance should apply to all data used as model input, including measures for data management and security throughout the data lifecycle. | Expectation (IRB); Design (other) | All | SI | ECB-IM GT para. 9; ECB-IM GT para. 10 |
| DAT-07 | Where human judgement sets the target variable, such as unlikeliness-to-pay flags, clear guidance and regular checks should ensure consistent labelling. | Expectation (IRB); Design (other) | All | SI | ECB-IM GT para. 11 |
| DAT-08 | Data used for ECL should be relevant to the portfolio and, as far as possible, accurate, reliable and complete. | Expectation | ECL | All | EBA-ECL para. 67(b) |
| DAT-09 | A data quality framework should cover all relevant risk data used in the ICAAP. | Expectation | ICAAP | SI | ECB-ICAAP para. 84 |
| DAT-10 | The stress testing programme should be supported by an adequate data infrastructure. | Expectation | Stress | All | EBA-ST para. 33 |
| DAT-11 | Data proxies, exclusions and manual corrections will be logged, justified and assessed for their effect on model output. | Design | All | All | — |

## Development and documentation

| ID | Requirement | Type | Models | Inst. | Source |
|---|---|---|---|---|---|
| DEV-01 | The model must have good predictive power, must not distort own funds requirements and must have no material biases. | Law | IRB | All | CRR Art. 174(a); CRR Art. 174 |
| DEV-02 | Supervisors verify that the design is adequate for its application and that alternative assumptions or approaches were analysed. | Law (IRB); Design (other) | All | All | RTS-AM Art. 38(a); RTS-AM Art. 38(b) |
| DEV-03 | Statistical models must be complemented by human judgement and oversight that review model-based assignments and ensure appropriate use. | Law (IRB); Design (other) | All | All | CRR Art. 174(e) |
| DEV-04 | The institution must document the design and operational details of its rating systems. For statistical models this includes theory, assumptions, data sources, out-of-time and out-of-sample tests, and circumstances in which the model does not work effectively. | Law | IRB | All | CRR Art. 175(1); CRR Art. 175(4) |
| DEV-05 | Documentation should let a qualified third party understand the methodology, assumptions, limitations and use of the model and replicate its development and implementation. | Expectation (IRB); Design (other) | All | SI | ECB-IM GT para. 4 |
| DEV-06 | Supervisors verify that documentation describes weaknesses and limitations, whether key assumptions are met, and when the model may perform below expectations. | Law (IRB); Design (other) | All | All | RTS-AM Art. 31(7) |
| DEV-07 | Complexity should be justified. Unnecessarily complex approaches should be avoided by weighing complexity against performance. | Expectation (IRB); Design (other) | All | SI | ECB-IM GT para. 60 |
| DEV-08 | The materiality of all risks, including climate-related and environmental risks, should be assessed in the model life cycle. Relevant and material drivers should be included in Pillar 1 models. | Expectation | IRB | SI | ECB-IM GT para. 29 |
| DEV-09 | Documentation of automated credit decision models should cover methodology, assumptions, inputs, bias detection and prevention, and the use of outputs in decisions. | Expectation | Scoring | All | EBA-LOM para. 55 |
| DEV-10 | Each development will start with a short design brief: purpose, intended uses, uses that are not allowed, target portfolio, success criteria and a simple benchmark model. | Design | All | All | — |

## Validation

### Scope and frequency

| ID | Requirement | Type | Models | Inst. | Source |
|---|---|---|---|---|---|
| VAL-01 | The institution must have robust systems to validate the accuracy and consistency of rating systems, processes and the estimation of all relevant risk parameters. | Law | IRB | All | CRR Art. 185(a) |
| VAL-02 | All Pillar 1 internal models should have an initial validation and then an annual internal validation. | Expectation | IRB | SI | ECB-IM GT para. 18 |
| VAL-03 | Realised default rates must be compared regularly with estimated PDs per grade, with analogous analysis for own estimates of LGD and conversion factors. The analysis and its documentation must be updated at least annually. | Law | IRB | All | CRR Art. 185(b); RTS-AM Art. 11(3) |
| VAL-04 | The validation policy should set the frequency of full validations. For material rating systems it should be at least once every three years. | Expectation | IRB | SI | ECB-IM CR para. 52 |
| VAL-23 | A rating system approved at several levels of the group should be validated at each of those levels, and responsibility should stay at the level of approval. | Expectation | IRB | SI | ECB-IM CR para. 48; ECB-IM CR para. 49 |
| VAL-05 | Full validation will follow the tier: every year (Tier 1), every 2 years (Tier 2) and every 3 years (Tier 3). For IRB this is stricter than VAL-04; an institution can relax it to that limit if annual validation stays robust. | Design | All | All | — |
| VAL-06 | A new or materially changed rating system must be validated before it is used for own funds requirements and internal risk management. | Law (IRB); Design (other) | All | All | RTS-AM Art. 11(4) |
| VAL-07 | ECL models should be validated when first developed and when significantly changed, and should remain suitable for their use on an ongoing basis. | Expectation | ECL | All | EBA-ECL para. 65; EBA-ECL para. 66 |
| VAL-08 | Stress testing programmes should be assessed at least annually, using quantitative tests such as back-testing of assumptions, parameters and results together with qualitative analysis. | Expectation | Stress | All | EBA-ST para. 17; EBA-ST para. 18 |
| VAL-09 | ICAAP methods should be validated in proportion to the materiality of the risk and the complexity of the method, respecting the principles behind the Pillar 1 standards. | Expectation | ICAAP | SI | ECB-ICAAP para. 88 |
| VAL-10 | The output quality of automated credit models should be assessed regularly, including by back-testing. | Expectation | Scoring | All | EBA-LOM para. 54(c) |
| VAL-11 | Statistical models for collateral valuation should be subject to robust and regular back-testing against observed transaction prices. | Expectation | Valuation | All | EBA-LOM para. 237(b) |

### Content

| ID | Requirement | Type | Models | Inst. | Source |
|---|---|---|---|---|---|
| VAL-12 | Supervisors verify that validation critically reviews the specification (data collection and cleansing, methodology, structure, variable selection), checks implementation in IT systems, tests performance, and verifies changes and their materiality. | Law (IRB); Design (other) | All | All | RTS-AM Art. 11(2) |
| VAL-13 | Validation methods must be consistent through time, and changes in methods and data must be documented. | Law (IRB); Design (other) | All | All | CRR Art. 185(d) |
| VAL-14 | Supervisors verify that validation methods set out objectives, standards, limitations, tests and data sets, with fixed targets and tolerances for defined metrics. | Law (IRB); Design (other) | All | All | RTS-AM Art. 12(c) |
| VAL-15 | Quantitative thresholds should exist at least for back-testing, discriminatory power, overrides and stability. A breach should trigger further investigation. | Expectation | IRB | SI | ECB-IM CR para. 52; ECB-IM CR para. 54 |
| VAL-16 | Validation should have its own access to the relevant databases, and its results should be verifiable by third-party experts. | Expectation (IRB); Design (other) | All | SI | ECB-IM CR para. 52 |
| VAL-17 | ECL validation should cover model inputs, model design, and model output and performance. | Expectation | ECL | All | EBA-ECL para. 67(b) |
| VAL-18 | The definition of default, its implementation and its use should be governed by adequate mechanisms and procedures. | Expectation | IRB | All | EBA-DOD para. 114 |

### Outcome

| ID | Requirement | Type | Models | Inst. | Source |
|---|---|---|---|---|---|
| VAL-19 | Supervisors verify that validation reports describe methods, tests, data and results, and that conclusions, findings and recommendations go directly to senior management and to the management body or its designated committee. | Law | IRB | All | RTS-AM Art. 13(a); RTS-AM Art. 13(b) |
| VAL-20 | ECL validation outcomes should be reported promptly to the appropriate level of authority. | Expectation | ECL | All | EBA-ECL para. 67(a) |
| VAL-21 | The validation process itself should be reviewed by independent parties for its effectiveness and independence. | Expectation (ECL); Design (other) | All | All | EBA-ECL para. 67(d) |
| VAL-22 | The yearly validation, from the data reference date to approval of the results, should take no more than one year. Deviations should be justified and reported to senior management. | Expectation | IRB | SI | ECB-IM CR para. 53 |

## Approval

| ID | Requirement | Type | Models | Inst. | Source |
|---|---|---|---|---|---|
| APR-01 | No model will be used before it is approved at the level set by its tier. The approval states permitted uses, conditions, expiry or review date, and open findings. | Design | All | All | — |
| APR-02 | Material aspects of rating and estimation processes must be approved by the management body or its designated committee, and by senior management. | Law | IRB | All | CRR Art. 189(1) |
| APR-07 | Approvals of material aspects should be documented and available for review by internal audit and the competent authority. | Expectation | IRB | SI | ECB-IM CR para. 27 |
| APR-03 | Prior supervisory permission is required to use the IRB approach, for each exposure class, each rating system and each approach to estimating LGD and conversion factors. | Law | IRB | All | CRR Art. 143(2) |
| APR-04 | IRB applications should be submitted only once the changes needed to remediate deficiencies have been made. | Expectation | IRB | SI | ECB-IM CR para. 31 |
| APR-05 | A model rated "Not fit for use" will not be approved. A model with a Critical finding needs a use restriction and an MRC decision. | Design | All | All | — |
| APR-06 | Temporary approval will last no longer than six months (*illustrative*), can be renewed once, and requires compensating controls. It is not available for IRB own funds calculations. | Design | All | All | — |

## Implementation and use

| ID | Requirement | Type | Models | Inst. | Source |
|---|---|---|---|---|---|
| USE-01 | Internal ratings and loss estimates must play an essential role in risk management, decision-making, credit approval, internal capital allocation and corporate governance (use test). | Law | IRB | All | CRR Art. 144(1)(b) |
| USE-02 | Where different estimates are used for risk weights and for internal purposes, this must be documented and reasonable. | Law | IRB | All | CRR Art. 179(1) |
| USE-03 | Supervisors verify that documentation covers the process for putting a new or changed model into production and the results of implementation tests. | Law (IRB); Design (other) | All | All | RTS-AM Art. 31(8) |
| USE-04 | An updated register should be kept of all current and past versions of the elements of a rating system. | Expectation | IRB | SI | ECB-IM CR para. 120 |
| USE-05 | Institutions should understand the models they use for automated credit decisions, including methodology, inputs, assumptions, limitations and outputs. | Expectation | Scoring | All | EBA-LOM para. 54 |
| USE-06 | Institutions should be fully aware of the limits of models and use qualitative tools, including expert judgement and critical analysis, as well as quantitative ones. | Expectation | All | All | EBA-IG para. 175 |
| USE-07 | A new use of an existing model will be treated as a change and assessed under Chapter 15. Use of a model for a purpose it was not designed for is itself part of the legal definition of model risk. | Design | All | All | — |
| USE-08 | Before go-live, results will be reconciled between the approved specification and the production system, with sign-off by the owner and IT. | Design | All | All | — |

### Overrides

| ID | Requirement | Type | Models | Inst. | Source |
|---|---|---|---|---|---|
| OVR-01 | The institution must document when judgement may override rating inputs or outputs, who approves overrides, and each override made. It must analyse the performance of overridden exposures. | Law | IRB | All | CRR Art. 172(3) |
| OVR-02 | Policies should set a maximum acceptable override rate per model, with measures if it is breached. | Expectation | IRB | All | EBA-PDLGD para. 205 |
| OVR-03 | Model performance should be assessed before and after output overrides. | Expectation | IRB | All | EBA-PDLGD para. 207 |
| OVR-04 | Automated credit decision models should have control mechanisms, overrides and escalation procedures within the regular credit decision framework. | Expectation | Scoring | All | EBA-LOM para. 54(d) |

## Ongoing monitoring

| ID | Requirement | Type | Models | Inst. | Source |
|---|---|---|---|---|---|
| MON-01 | The institution must have a regular validation cycle that includes monitoring of performance and stability, review of specification, and testing of outputs against outcomes. | Law (IRB); Design (other) | All | All | CRR Art. 174(d) |
| MON-02 | Estimates must be reviewed when new information comes to light and at least annually. | Law | IRB | All | CRR Art. 179(1)(c) |
| MON-03 | The review framework should define scope, frequency, metrics, thresholds and actions for adverse results. | Expectation (IRB); Design (other) | All | All | EBA-PDLGD para. 217 |
| MON-04 | Conditions for more frequent reviews should be specified, such as major changes in risk profile, credit policy or IT. PD and LGD models should be reviewed when economic conditions change significantly from those in the development data. | Expectation (IRB); Design (other) | All | All | EBA-PDLGD para. 219 |
| MON-05 | Supervisors verify that threshold breaches are communicated to the appropriate senior managers, with clear guidance on how results are considered. | Law (IRB); Design (other) | All | All | RTS-AM Art. 40(d) |
| MON-06 | The institution must have sound internal standards for significant deviations between realised and expected values. Where realised values keep exceeding expected values, estimates must be revised upward. | Law | IRB | All | CRR Art. 185(e) |
| MON-07 | The performance of technology-enabled credit models should be monitored continuously, with timely remediation when issues appear. | Expectation | Scoring | All | EBA-LOM para. 53(f) |
| MON-08 | A regular cycle for the full review of rating systems should be defined, considering their materiality and covering all aspects of development and quantification. | Expectation | IRB | All | EBA-PDLGD para. 220 |
| MON-09 | The model owner will monitor and the validation function will check. Both may share data and tools, but validation keeps its own conclusions. | Design | All | All | — |

## Deficiencies, conservatism and overlays

| ID | Requirement | Type | Models | Inst. | Source |
|---|---|---|---|---|---|
| DEFI-01 | The institution should have guidelines for identifying and mitigating known measurement uncertainty and model deficiencies, applied consistently across the group. | Expectation (IRB); Design (other) | All | SI | ECB-IM GT para. 12 |
| DEFI-02 | IRB estimates must include appropriate adjustments to overcome biases, plus a sufficient MoC related to the expected range of estimation errors. | Law | IRB | All | CRR Art. 179(1)(f) |
| DEFI-03 | Deficiencies should be classified as category A (data and methodology) or category B (changes in underwriting, risk appetite, collection and recovery policies, and other sources of uncertainty). General estimation error forms category C of the MoC. | Expectation | IRB | All | EBA-PDLGD para. 36; EBA-PDLGD para. 42 |
| DEFI-04 | The final MoC should be the sum of the categories, be added to the best estimate and never lower it. | Expectation | IRB | All | EBA-PDLGD para. 45; EBA-PDLGD para. 46; EBA-PDLGD para. 47 |
| DEFI-05 | A MoC should not replace fixing the cause. A plan should rectify deficiencies within a reasonable time. | Expectation | IRB | All | EBA-PDLGD para. 50 |
| DEFI-11 | Internal reporting should show the MoC separately for categories A, B and C. | Expectation | IRB | All | EBA-PDLGD para. 51 |
| DEFI-06 | Temporary adjustments to ECL allowances should be an interim solution. If the cause is expected to have an ongoing effect, the methodology should be updated in the near term. | Expectation | ECL | All | EBA-ECL para. 54; EBA-ECL para. 55 |
| DEFI-07 | Temporary ECL adjustments should be directionally consistent with forward-looking forecasts, documented and subject to appropriate governance. | Expectation | ECL | All | EBA-ECL para. 56 |
| DEFI-08 | Uncertainty in ICAAP risk quantification should be addressed by more conservatism. | Expectation | ICAAP | SI | ECB-ICAAP para. 76 |
| DEFI-09 | Every overlay will have an owner, a rationale, a quantified effect, an expiry date of no more than 12 months and an exit plan (*illustrative*). Renewal needs MRC approval. | Design | All | All | — |
| DEFI-10 | An overlay above 10% of the model's output (*illustrative*) will be treated as a model in its own right and validated. | Design | All | All | — |

## Model changes

| ID | Requirement | Type | Models | Inst. | Source |
|---|---|---|---|---|---|
| CHG-01 | Prior supervisory permission is required for material changes to a rating system or its range of application. All changes to rating systems must be notified. | Law | IRB | All | CRR Art. 143(3); CRR Art. 143(4) |
| CHG-02 | Supervisors verify that the change policy covers responsibilities and approval, definitions and classification metrics, procedures to identify, monitor and notify changes, and implementation. | Law (IRB); Design (other) | All | All | RTS-AM Art. 84(a); RTS-AM Art. 84(b); RTS-AM Art. 84(c); RTS-AM Art. 84(d) |
| CHG-03 | A unit independent of the one that classified the change should confirm the assessment and classification (four-eyes principle). | Expectation (IRB); Design (other) | All | SI | ECB-IM CR para. 102 |
| CHG-04 | In case of doubt, a change should be assigned to the category of highest potential materiality. | Expectation (IRB); Design (other) | All | SI | ECB-IM CR para. 101 |
| CHG-05 | Policies should provide that model changes result at least from the review of estimates, independent validation, legal changes, internal audit and supervisory review. | Expectation | IRB | All | EBA-PDLGD para. 215 |
| CHG-08 | An approved material change should be implemented without undue delay, generally within three months of notification of the permission. | Expectation | IRB | SI | ECB-IM GT para. 79 |
| CHG-09 | The effect of a material change on the use of the parameters should be assessed and documented, and related policies kept relevant. | Expectation (IRB); Design (other) | All | SI | ECB-IM CR para. 108 |
| CHG-06 | For non-IRB models, changes will be classed as **material** (new method, new use, or output change ≥ 5%), **moderate** (≥ 1%) or **minor** (*illustrative*). Material changes need validation and approval as for a new model. | Design | ECL, Scoring, Valuation, ICAAP, Stress | All | — |
| CHG-07 | A series of small changes will be assessed together, so that a material change cannot be split into minor ones. | Design | All | All | — |

## Vendor, pool and outsourced models

| ID | Requirement | Type | Models | Inst. | Source |
|---|---|---|---|---|---|
| VEN-01 | For delegated or purchased rating systems, supervisors verify that senior management and the management body are actively involved, staff understand the delegated tasks, continuity is ensured, audit is not limited and the authority has full access. | Law | IRB | All | RTS-AM Art. 4(1) |
| VEN-02 | Vendor secrecy is no exemption: the institution must still show that the documentation requirements are met. | Law | IRB | All | CRR Art. 175(5) |
| VEN-03 | A purchased risk model should be validated and calibrated to the institution's own circumstances. | Expectation | All | All | EBA-IG para. 174 |
| VEN-04 | Supervisors verify that a third party that develops a rating system does not also validate it. Where data are pooled across institutions, it may assist with validation tasks that need access to the pooled data. | Law | IRB | All | RTS-AM Art. 4(2); RTS-AM Art. 4(3) |
| VEN-05 | Where ECL validation is outsourced, the institution should remain responsible for its effectiveness. | Expectation | ECL | All | EBA-ECL para. 67(a) |
| VEN-06 | Vendor models should not be imported mechanistically into the ICAAP. The institution should fully understand them and tailor them to its business and risk profile. | Expectation | ICAAP | SI | ECB-ICAAP para. 83 |
| VEN-07 | The institution should keep adequate in-house knowledge and independently monitor third-party performance. | Expectation (IRB); Design (other) | All | SI | ECB-IM GT para. 87; ECB-IM GT para. 91 |
| VEN-09 | A robust contingency plan should cover the risk that third-party rating systems are not sufficiently maintained. | Expectation | IRB | SI | ECB-IM GT para. 86 |
| VEN-08 | Contracts for vendor models will secure access to documentation, test results, change notices and audit rights, and include an exit plan. | Design | All | All | — |

## Retirement

| ID | Requirement | Type | Models | Inst. | Source |
|---|---|---|---|---|---|
| RET-01 | Retirement will need approval at the model's tier level, a check of dependent models and reports, and a confirmed replacement or fallback. | Design | All | All | — |
| RET-02 | Retired models will stay in the inventory with their final version, data and documentation for the applicable retention period. | Design | All | All | — |
| RET-03 | An IRB model will not be withdrawn without first confirming the supervisory permission or notification that applies. | Design | IRB | All | — |
| RET-04 | An institution that no longer meets the IRB requirements must notify the competent authority. It must then present a plan for timely return to compliance and realise it, or show that the effect is immaterial. | Law | IRB | All | CRR Art. 146; CRR Art. 146(a); CRR Art. 146(b) |

# Oversight

## Findings and remediation

| ID | Requirement | Type | Models | Inst. | Source |
|---|---|---|---|---|---|
| FND-01 | Validation results and recommendations should lead to measures that remedy the deficiencies, and their status should be tracked. | Expectation (IRB); Design (other) | All | SI | ECB-IM CR para. 57; ECB-IM CR para. 59 |
| FND-02 | A defined process, for example a committee, should decide on measures, owners and timelines. Senior management should be directly involved at least for material rating systems. | Expectation (IRB); Design (other) | All | SI | ECB-IM CR para. 58 |
| FND-03 | Senior management must be regularly informed by the CRCU about the performance of the rating process, areas needing improvement and progress on known deficiencies. | Law | IRB | All | CRR Art. 189(2) |
| FND-04 | Where ECL performance thresholds are significantly breached, remedial action should be taken, up to recalibration or redevelopment. | Expectation | ECL | All | EBA-ECL para. 67(b) |
| FND-05 | Findings from validation, audit, monitoring and supervisors will be kept in one register with the severities in Section 18.2. Only the function that raised a finding can close it, after checking evidence. | Design | All | All | — |

## Measuring model risk

| ID | Requirement | Type | Models | Inst. | Source |
|---|---|---|---|---|---|
| MEA-01 | The institution should have guidelines and methods for the qualitative and/or quantitative assessment and measurement of its model risk. | Expectation (IRB); Design (other) | All | SI | ECB-IM GT para. 12 |
| MEA-02 | Supervisors should assess how far and for which purposes models are used in decisions, the impact of model risk, and the soundness of controls such as approval, regular review and awareness of deficiencies. | Expectation | All | All | EBA-SREP para. 211 |
| MEA-03 | Supervisors should assess model risk of non-regulatory models, including AI and ICAAP models, under operational risk. Model risk of regulatory approved models is listed as a sub-category of credit risk. | Expectation | All | All | EBA-SREP para. 210; EBA-SREP para. 137 |
| MEA-04 | The institution must have strategies and processes to assess and maintain internal capital that covers the risks it is or might be exposed to. Material model risk is included. | Law | All | All | CRD Art. 73 |

### Model risk in capital

| ID | Requirement | Type | Models | Inst. | Source |
|---|---|---|---|---|---|
| CAP-01 | Supervisors should set additional own funds (P2R) for regulatory model deficiencies only where this is more appropriate than other measures, and only as an interim measure. If the output floor becomes binding, they should remove any part of the P2R it already covers. | Expectation | IRB | All | EBA-SREP para. 316; EBA-SREP para. 317 |
| CAP-02 | IRB estimation error will stay in the MoC. An ICAAP add-on for model risk will cover only what remains after MoC, overlays, P2R and the output floor. | Design | All | All | — |

## Reporting

| ID | Requirement | Type | Models | Inst. | Source |
|---|---|---|---|---|---|
| REP-01 | Management reporting must cover at least the risk profile by grade, migration across grades, estimated parameters per grade, and realised against expected outcomes. | Law | IRB | All | CRR Art. 189(3); RTS-AM Art. 15(a) |
| REP-02 | Reports should state the materiality of each rating system, its strengths and limitations, and its status in the light of validation and audit actions. | Expectation | IRB | SI | ECB-IM CR para. 34 |
| REP-03 | Senior management and the management body should receive an aggregated overview of validation results for each rating system at least annually. | Expectation (IRB); Design (other) | All | SI | ECB-IM CR para. 36 |
| REP-04 | Risk reports should be timely, accurate, concise, understandable and meaningful. | Expectation | All | All | EBA-IG para. 177 |
| REP-05 | Overall ICAAP validation conclusions should be reported to senior management and the management body. | Expectation | ICAAP | SI | ECB-ICAAP para. 90 |
| REP-06 | Internal control functions should report major deficiencies to the management body in writing, with impact, recommendations and corrective measures. | Expectation | All | All | EBA-IG para. 167 |

## Internal audit

| ID | Requirement | Type | Models | Inst. | Source |
|---|---|---|---|---|---|
| AUD-01 | Internal audit, or a comparable independent unit, must review the rating systems and their operations at least annually, including the credit function and the estimation of PD, LGD, EL and conversion factors. | Law | IRB | All | CRR Art. 191 |
| AUD-02 | Supervisors verify that this annual review covers all rating systems, the credit risk control function, the credit approval process and the validation function. | Law | IRB | All | RTS-AM Art. 17(1) |
| AUD-03 | The annual review can take the form of a general risk assessment that drives the audit plan. High-risk areas should get a deep dive, and all other areas should get one at least every three years. | Expectation | IRB | SI | ECB-IM CR para. 62; ECB-IM CR para. 63 |
| AUD-04 | Internal audit should verify the integrity of the processes behind the institution's methods, and the assumptions and information sources used in its internal models. | Expectation | All | All | EBA-IG para. 231 |
| AUD-07 | Internal audit should be effectively separated from staff who operate the models, including validation and risk control, and report directly to the management body. | Expectation (IRB); Design (other) | All | SI | ECB-IM GT para. 26 |
| AUD-05 | Audit recommendations should have a formal follow-up procedure. | Expectation | All | All | EBA-IG para. 236 |
| AUD-08 | As best practice, action plans for audit findings should be approved by the audit committee or the appropriate management level, with status reports at least annually. | Expectation (IRB); Design (other) | All | SI | ECB-IM GT para. 28 |
| AUD-06 | Internal audit will review this framework, including the MRM function and the MRC, at least every three years. | Design | All | All | — |

# Requirements for specific models

### IRB models (PD, LGD, conversion factors)

| ID | Requirement | Type | Models | Inst. | Source |
|---|---|---|---|---|---|
| IRB-01 | The institution must document the definitions of default and loss it uses internally and ensure they are consistent with the CRR. | Law | IRB | All | CRR Art. 175(3) |
| IRB-02 | The institution must regularly perform a credit risk stress test of its total capital requirements for credit risk, using severe but plausible scenarios that include ESG risk drivers. | Law | IRB | All | CRR Art. 177(2); CRR Art. 177(2a) |
| IRB-03 | Institutions should correct identified biases to the extent possible and monitor whether the adjustments remain adequate. | Expectation | IRB | All | EBA-PDLGD para. 38; EBA-PDLGD para. 40 |
| IRB-04 | An updated register should be kept of all current and past versions of the default definition, with scope, approvals, dates and changes. | Expectation | IRB | All | EBA-DOD para. 113 |

### IFRS 9 expected credit loss models

| ID | Requirement | Type | Models | Inst. | Source |
|---|---|---|---|---|---|
| ECL-01 | ECL allowances should be appropriate: consistent with neutrality, and neither understated nor overstated. | Expectation | ECL | All | EBA-ECL para. 73 |
| ECL-02 | Forward-looking information, including macroeconomic factors, should be reflected in ECL estimates using experienced credit judgement. | Expectation | ECL | All | EBA-ECL para. 68 |
| ECL-03 | The institution should be able to show that forward-looking information has a link to the credit risk drivers of the portfolio. | Expectation | ECL | All | EBA-ECL para. 71 |
| ECL-04 | Macroeconomic forecasts should be applied consistently across portfolios whose drivers they affect in the same way. | Expectation | ECL | All | EBA-ECL para. 72 |
| ECL-05 | Validation will test staging criteria, scenario weights and temporary adjustments, not only the risk parameters. | Design | ECL | All | — |
| ECL-06 | Removal of the MoC and other regulatory adjustments from reused IRB parameters will be documented and validated. | Design | ECL | All | — |

### Scoring and automated credit decisions

| ID | Requirement | Type | Models | Inst. | Source |
|---|---|---|---|---|---|
| SCR-01 | Credit policies should specify the use of automated models in creditworthiness assessment and set governance for their design, use and model risk. | Expectation | Scoring | All | EBA-LOM para. 41 |
| SCR-02 | Policies should detect and prevent bias and ensure the quality of input data. | Expectation | Scoring | All | EBA-LOM para. 54(a) |
| SCR-03 | Inputs and outputs should be traceable, auditable, robust and resilient. | Expectation | Scoring | All | EBA-LOM para. 54(b) |
| SCR-04 | The management body should sufficiently understand technology-enabled credit granting, its limits and its impact. | Expectation | Scoring | All | EBA-LOM para. 53(b) |
| SCR-05 | Monitoring will cover approval rates, override rates and performance by customer segment, and the effect of rejected applicants missing from the data. | Design | Scoring | All | — |

### Collateral valuation models

| ID | Requirement | Type | Models | Inst. | Source |
|---|---|---|---|---|---|
| COL-01 | Policies should set the criteria for using advanced statistical models to value, revalue and monitor collateral, including track record, property-specific variables, minimum information and model uncertainty. | Expectation | Valuation | All | EBA-LOM para. 236 |
| COL-02 | Models should be property- and location-specific at sufficient granularity, and based on a sufficiently large, representative sample of transactions and up-to-date, high-quality data. | Expectation | Valuation | All | EBA-LOM para. 237 |
| COL-03 | The institution should understand the methodology, inputs and assumptions, keep documentation up to date, and remain responsible for the models' appropriateness and performance. | Expectation | Valuation | All | EBA-LOM para. 238 |

### ICAAP and stress testing models

| ID | Requirement | Type | Models | Inst. | Source |
|---|---|---|---|---|---|
| ICP-01 | The management body should approve key elements of the ICAAP, including risk quantification methodologies. | Expectation | ICAAP | SI | ECB-ICAAP para. 15 |
| ICP-02 | An institution is not expected to implement methods it does not fully understand and therefore does not use for its own risk management. | Expectation | ICAAP | SI | ECB-ICAAP para. 83 |
| ICP-03 | Diversification effects should be assumed prudently and disclosed transparently. At least for inter-risk diversification, gross figures should also be reported. | Expectation | ICAAP | SI | ECB-ICAAP para. 85; ECB-ICAAP para. 86 |
| STR-01 | When setting scenarios, institutions should be aware of model risk, ensure regular expert review of model assumptions and mechanics, and apply a sufficient degree of conservatism. | Expectation | Stress | All | EBA-ST para. 63 |
| STR-02 | The assessment of the programme should consider model performance, including on out-of-sample data, model assumptions and the sensitivity of results to them. | Expectation | Stress | All | EBA-ST para. 19 |
| STR-03 | The management body should understand the programme well enough to challenge key modelling assumptions and scenario selection. | Expectation | Stress | All | EBA-ST para. 25 |
| STR-04 | The programme should be documented, including approach, roles, processes and an inventory of the IT applications used. | Expectation | Stress | All | EBA-ST para. 20 |

## AI and machine learning

### High-risk AI systems (from 2 December 2027)

| ID | Requirement | Type | Models | Inst. | Source |
|---|---|---|---|---|---|
| AIR-01 | A provider that considers an Annex III system not to be high-risk must document its assessment before the system is put into service. | Law | AI | All | AIA Art. 6(4) |
| AIR-02 | A risk management system must run through the whole lifecycle. Where Union law already requires internal risk management processes, it can be combined with them. | Law | AI | All | AIA Art. 9(1); AIA Art. 9(2); AIA Art. 9(10) |
| AIR-03 | Training, validation and testing data must be relevant, sufficiently representative and, to the best extent possible, free of errors and complete. | Law | AI | All | AIA Art. 10(3) |
| AIR-04 | The system must be transparent enough for deployers to interpret and use its output appropriately, and must allow effective human oversight. | Law | AI | All | AIA Art. 13(1); AIA Art. 14(1) |
| AIR-05 | It must reach an appropriate level of accuracy, robustness and cybersecurity throughout its lifecycle. | Law | AI | All | AIA Art. 15(1) |
| AIR-06 | For providers that are financial institutions, most of the quality management system obligation is deemed fulfilled by complying with financial services rules on internal governance. Points (g), (h) and (i) of AIA Art. 17(1) still apply separately. | Law | AI | All | AIA Art. 17(4) |
| AIR-07 | Deployers must use the system according to its instructions, assign human oversight to competent and trained people, and monitor its operation. | Law | AI | All | AIA Art. 26(1); AIA Art. 26(2); AIA Art. 26(5) |
| AIR-08 | Deployers must inform natural persons that they are subject to the use of a high-risk system that makes or assists decisions about them. | Law | AI | All | AIA Art. 26(11) |
| AIR-09 | Deployers of creditworthiness systems must carry out a fundamental rights impact assessment before first use. | Law | AI | All | AIA Art. 27(1) |

### ML in internal models

| ID | Requirement | Type | Models | Inst. | Source |
|---|---|---|---|---|---|
| MLR-01 | Governance should reflect ML risks across data, validation, changes and skills, in all three lines. | Expectation (IRB); Design (other) | AI | SI | ECB-IM GT para. 35 |
| MLR-02 | Validation should challenge whether complexity is justified, test robustness to hyperparameters and randomness, and focus on out-of-sample and out-of-time performance. | Expectation (IRB); Design (other) | AI | SI | ECB-IM GT para. 43 |
| MLR-03 | Moving from a largely traditional to a mostly ML-based design should generally be classified as a material change. | Expectation | IRB | SI | ECB-IM GT para. 39 |
| MLR-04 | Dynamic models should be justified and monitored for drift. Material changes should not be implemented automatically, and a series of small automatic changes should be tracked for cumulative materiality. | Expectation (IRB); Design (other) | AI | SI | ECB-IM GT para. 41 |
| MLR-05 | Explainability techniques should support plausible and intuitive estimates, be documented with their weaknesses, and be adapted to each stakeholder. | Expectation (IRB); Design (other) | AI | SI | ECB-IM GT para. 62; ECB-IM GT para. 63; ECB-IM GT para. 65 |
| MLR-06 | Documentation should allow replication, including hyperparameters and random seeds. | Expectation (IRB); Design (other) | AI | SI | ECB-IM GT para. 59 |
| MLR-07 | Many overrides, or a build-up of poor justifications, should be treated as a strong sign that the ML model's design is questionable. | Expectation (IRB); Design (other) | AI | SI | ECB-IM GT para. 74 |
| MLR-08 | Input data should undergo additional exploratory analysis covering formats, missing values and potential bias. | Expectation (IRB); Design (other) | AI | SI | ECB-IM GT para. 51 |
