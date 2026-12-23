# Appendices

## Appendix A. Terms of reference of the Model Risk Committee

| Item | Provision |
|---|---|
| Purpose | Oversee model risk, take the decisions assigned by this framework, and prepare decisions of the Management Body |
| Chair | Chief Risk Officer; deputy: Head of MRM |
| Voting members | CRO, CFO or delegate, Head of MRM, Head of the CRCU, one senior representative each of retail and corporate business, Head of Data or IT |
| Non-voting members | Head of Validation (opinion recorded for every model), Head of Compliance, Internal Audit as observer |
| Meetings | At least quarterly; extraordinary meetings within five working days at the request of any member |
| Quorum | Two thirds of the voting members, including the Chair or deputy and at least one business representative |
| Decisions | Simple majority; the Chair has the casting vote. Business representatives alone cannot form a majority |
| Conflicts of interest | Model owners present their case but do not vote on their own model |
| Papers | Sent at least five working days in advance; validation reports are attached in full |
| Minutes | Record decisions, reasons, conditions, dissenting views and the opinion of the Head of Validation; issued within ten working days |
| Reporting | Summary to the Risk Committee after each meeting |
| Review | Yearly self-assessment of effectiveness, reported to the Risk Committee |

~ **Matters for decision:** approval of non-IRB Tier 1 models and material changes; temporary approvals; restrictions of use; overlays; the validation plan; action plans for Critical and High findings; exceptions; level 2 standards; lowering of tiers.

~ **Matters for recommendation:** this framework; the model risk appetite; approval of material aspects of IRB rating systems; the annual model risk assessment.

~ **Standing agenda:** (1) minutes and actions; (2) KRIs and appetite; (3) models for approval; (4) validation results; (5) findings and extensions; (6) overlays; (7) supervisory matters; (8) regulatory change.

## Appendix B. Responsibility matrix

~ R = responsible, A = accountable, C = consulted, I = informed. "Approves" marks approvals that the law reserves for the level shown: for IRB under CRR Art. 189(1), and for risk policies under CRD Art. 76(1). For IRB, the Management Body may act through a designated committee.

| Activity | Owner | Developer / CRCU | Validation | MRM | MRC | Senior mgmt | Mgmt body | Audit |
|---|---|---|---|---|---|---|---|---|
| Framework and policy | C | C | C | R | C | A | Approves | I |
| Inventory entry | A/R | C | I | C | I | I | I | I |
| Tiering | R | C | C | A | I | I | I | I |
| Development and documentation | A | R | I | I | I | I | I | I |
| Initial and periodic validation | C | C | A/R | I | I | I | I | I |
| Approval, Tier 1 | R | C | C | C | A | I | I | I |
| Approval, IRB material aspects | R | C | C | C | C | Approves | Approves | I |
| Monitoring | A | R | C | I | I | I | I | I |
| Overlays | R | C | C | C | A | I | I | I |
| Change classification | R | R | C | C | A | I | I | I |
| Finding remediation | A | R | C | C | I | I | I | I |
| Aggregate model risk report | C | C | C | R | A | C | I | I |
| Independent review of framework | C | C | C | C | C | I | I | A/R |

## Appendix C. Key risk indicators

~ All thresholds are illustrative and must be calibrated to the institution.

| KRI | Indicator | Green | Amber | Red |
|---|---|---|---|---|
| KRI-01 | Models in use without an approved owner | 0 | – | ≥ 1 |
| KRI-02 | Tier 1 and IRB validations overdue | 0 | 1, by < 30 days | ≥ 2, or any ≥ 30 days |
| KRI-03 | Other validations overdue | < 5% | 5–10% | > 10% |
| KRI-04 | Open Critical findings without approved mitigation | 0 | – | ≥ 1 |
| KRI-05 | High findings past deadline | < 5% | 5–15% | > 15% |
| KRI-06 | Credit RWEA on models with high or very high residual risk | < 10% | 10–20% | > 20% |
| KRI-07 | ECL stock on models with high or very high residual risk | < 10% | 10–20% | > 20% |
| KRI-08 | Net ECL overlays as a share of modelled ECL | < 5% | 5–15% | > 15% |
| KRI-09 | Overlays past expiry date | 0 | 1 | ≥ 2 |
| KRI-10 | Override rate against the limit per model | < 80% of limit | 80–100% | > limit |
| KRI-11 | Tier 1 models with a red monitoring signal | 0 | 1 | ≥ 2 |
| KRI-12 | Models used outside their approved purpose | 0 | – | ≥ 1 |
| KRI-13 | Vacancy rate in validation and MRM | < 10% | 10–20% | > 20% |

## Appendix D. Model inventory record

| Block | Fields | Example (invented) |
|---|---|---|
| Identity | ID, name, version, type, legal entities, status | CR-PD-014, SME PD model, version 3.1, IRB, in use |
| Ownership | Owner, developer, validator, approval body | Head of CRCU; IRB development team; validation team 2; Management Body committee |
| Purpose | Permitted uses, uses not allowed, range of application, start date | Rating, pricing and capital for SMEs with turnover up to EUR 50 million; not for start-ups under 24 months |
| Classification | Materiality, complexity, tier, overrides, date of last review | Medium, medium, Tier 2, none |
| Method | Technique, ML flag, dynamic flag, AI Act classification, vendor | Logistic regression in two modules; no; no; legal assessment recorded; none |
| Data | Sources, reference period, proxies, personal data flag | Financial statements, account behaviour; 2012 to 2024; none; yes |
| Links | Upstream and downstream models, systems, reports | Feeds SME ECL model and concentration model |
| Control | Last and next validation, outcome, findings, overlays, MoC, restrictions | March 2026; March 2027; fit with findings; two Medium; MoC in categories A and C |
| Regulatory | Permission date, change category, notifications | Permission for version 3.0; version 3.1 notified |
| History | Versions, changes, approvals | Change log |

## Appendix E. Validation report template and test catalogue

### E.1 Report template

| Chapter | Content |
|---|---|
| 1. Management summary | Overall rating, main weaknesses, conditions, one page |
| 2. Scope and independence | Type of validation, reference date, data, validators, statement of independence |
| 3. Model description | Purpose, use, method, changes since the last validation |
| 4. Conceptual soundness | Theory, assumptions, alternatives |
| 5. Data | Quality, representativeness, exclusions |
| 6. Performance | Tests, thresholds, results, interpretation |
| 7. Implementation and use | Reconciliation, permitted use, overrides |
| 8. Overlays and conservatism | Justification, amount, double counting |
| 9. Earlier findings | Status and effectiveness of remediation |
| 10. New findings | Severity, effect, owner, deadline |
| 11. Limits of this validation | What could not be tested, and why |
| Annex | Detailed results, code references, comments of the owner |

### E.2 Test catalogue with illustrative thresholds

~ The Jeffreys test, the t-test, the AUC and its generalised form, and the population stability index are among the tools in the ECB's instructions for reporting validation results of internal models. The thresholds below are illustrative Bank standards and do not come from those instructions.

| Model | Property | Metric | Green | Amber | Red |
|---|---|---|---|---|---|
| PD | Discrimination | Fall in AUC against development | Below 0.03 | 0.03 to 0.05 | Above 0.05 |
| PD | Calibration | Jeffreys test, one-sided p-value for underestimation | Above 10% | 5% to 10% | Below 5% |
| PD | Stability | Population stability index | Below 0.10 | 0.10 to 0.25 | Above 0.25 |
| PD | Concentration | Share of customers in the largest grade | Below 25% | 25% to 35% | Above 35% |
| LGD, CCF | Discrimination | Fall in generalised AUC against development | Below 0.03 | 0.03 to 0.05 | Above 0.05 |
| LGD, CCF | Calibration | One-sided t-test, p-value for underestimation | Above 10% | 5% to 10% | Below 5% |
| ECL | Outcome | 12-month ECL against realised loss, deviation | Within 10% | 10% to 20% | Above 20% |
| ECL | Staging | Share of defaults that were never in stage 2 | Below 10% | 10% to 25% | Above 25% |
| Scoring | Discrimination | Relative fall in Gini | Below 5% | 5% to 10% | Above 10% |
| Valuation | Accuracy | Median absolute error against sale price | Below 8% | 8% to 12% | Above 12% |
| Valuation | Bias | Median error (positive means overvaluation) | Within 3% | 3% to 5% | Above 5% |
| All | Overrides | Override rate against the limit | Below 80% | 80% to 100% | Above limit |
| All | Implementation | Unexplained differences in recalculation | None | – | One or more |

## Appendix F. Forms

### F.1 Approval memo

| Field | Content |
|---|---|
| Model, version, owner | |
| Decision requested | New approval, change, temporary approval, extension, retirement |
| Permitted uses and uses not allowed | |
| Tier and reasons | |
| Validation rating and main findings | |
| Effect on RWEA, ECL or decisions | Before, after, by segment |
| Overlays and restrictions | |
| Opinion of the validation function | |
| Opinion of the MRM function | |
| Supervisory step required | None, notification, permission |
| Decision, conditions, deadlines, date | |

### F.2 Overlay record

| Field | Content |
|---|---|
| Model affected and owner | |
| Risk not captured, with evidence | |
| Method and amount | Include direction and share of modelled output |
| Check for double counting | MoC, scenarios, other overlays |
| Opinion of the validation function | |
| Approval and expiry date | No more than 12 months |
| Exit plan | Model change, date, responsible person |

### F.3 Change form

| Field | Content |
|---|---|
| Model, version, owner | |
| Description and reason | |
| Effect before and after, in total and by segment | |
| Cumulative effect over 12 months | |
| Proposed category and criteria | |
| Independent confirmation | Name, date |
| Dependent models and reports | |
| Validation and supervisory steps | |
| Implementation date and fallback | |

### F.4 Finding record

| Field | Example (invented) |
|---|---|
| Reference and model | F-2026-031, retail LGD model |
| Fact | In 14% of closed cases, the date of the last recovery is missing |
| Standard not met | Section 8.2, completeness of input data |
| Cause | Field not mandatory in the collection system before 2023 |
| Effect | LGD could be underestimated by 0.4 to 0.9 percentage points |
| Severity | High |
| Mitigation | Category A margin of conservatism until the data are repaired |
| Action and owner | Reconstruct dates from payment records; Head of Collections |
| Deadline | 9 months |

## Appendix G. Worked examples

~ All figures are invented. They show how the rules work together.

### G.1 Tiering

| Model | Materiality | Complexity | Matrix | Override | Final tier |
|---|---|---|---|---|---|
| SME PD model (IRB): 3.2% of credit RWEA, two linked modules | Medium | Medium | Tier 2 | IRB floor already met; not classified as material under ECB criteria | Tier 2 |
| Consumer loan application score: gradient boosting, automatic decisions in a core portfolio, 0.8% of credit RWEA | High (role in decisions) | High (ML) | Tier 1 | None needed | Tier 1 |
| Concentration add-on in the ICAAP: 1.5% of economic capital, simulation | Medium | High | Tier 1 | None | Tier 1 |
| House price index for a run-off mortgage book: 0.3% of credit RWEA, single regression | Low | Low | Tier 3 | None | Tier 3 |

~ The second case shows why exposure alone is not enough. The portfolio is small, but the model decides without human review, and errors would affect many customers before anyone noticed.

### G.2 Residual risk score

~ The SME PD model is in Tier 2, so its inherent risk is medium. Its five control ratings are:

| Dimension | Rating | Reason |
|---|---|---|
| Validation outcome | Adequate | Fit with findings |
| Open findings | Adequate | Two Medium findings |
| Monitoring | Strong | All green |
| Data quality | Weak | Turnover missing for 9% of customers, no mitigation |
| Use and overrides | Strong | 60% of the override limit |

~ The weakest rating counts, so controls are weak and residual risk is **high**. If the Bank introduces a conservative default value and a repair plan, data quality becomes adequate and residual risk falls to **medium**. The score points directly to the action that helps most.

### G.3 Overlay

~ The mortgage ECL model does not capture higher heating costs for homes with poor energy efficiency. The modelled allowance is EUR 40.0 million. A segment analysis suggests an additional EUR 3.0 million.

- **Size:** 3.0 / 40.0 = 7.5% of the modelled output. This is below the 10% limit, so the overlay need not be validated as a model. It is above 1%, so the MRC decides.
- **Double counting:** the adverse scenario already contains higher energy prices. Its share, EUR 0.6 million, is deducted. The approved overlay is EUR 2.4 million, or 6.0%.
- **Expiry:** 12 months. The exit plan is to add the energy performance class as a risk driver at the next redevelopment.
- **Appetite:** total net overlays of the Bank rise from EUR 6.0 million to EUR 8.4 million. On a modelled ECL of EUR 120 million, this is 7.0%, which is amber.

### G.4 Monitoring signal

~ The consumer application score shows a population stability index of 0.27. The threshold for red is 0.25.

- **Report:** the owner informs the MRC at its next meeting.
- **Root cause:** a new online channel brought in younger applicants. Discrimination is still within tolerance overall, but the Gini for customers under 25 has fallen by 14%.
- **Decision:** manual review of applicants under 25 with scores close to the cut-off, and redevelopment with the new population within nine months.
- **Follow-up:** a finding of High severity is recorded, and the user sheet is updated.

### G.5 Model risk in the ICAAP

~ Two IRB models have high residual risk. The Bank applies a total capital ratio of 13% to convert RWEA into capital.

| Item | Corporate PD | Retail LGD |
|---|---|---|
| RWEA | EUR 2,400 million | EUR 3,000 million |
| Adverse end of the plausible range | +9% | +5% |
| Additional RWEA | EUR 216 million | EUR 150 million |
| Already covered by MoC | EUR 80 million | EUR 90 million |
| Remaining RWEA | EUR 136 million | EUR 60 million |
| Capital at 13% | EUR 17.7 million | EUR 7.8 million |

~ The models share default data, so no diversification is assumed: 17.7 + 7.8 = EUR 25.5 million. The supervisor already applies an add-on for these deficiencies that corresponds to EUR 5.0 million. The output floor is not binding. The amount considered in the ICAAP is therefore **EUR 20.5 million**.

## Appendix H. Application in less significant institutions

~ Less significant institutions are subject to the same law. The ECB guides cited in this framework are addressed to significant institutions and serve as good practice for others. The simplifications below are Bank standards that can be adapted, in agreement with the competent authority where relevant.

| Topic | SI baseline | Possible LSI variant |
|---|---|---|
| MRM function | Dedicated function | Named MRM officer within risk management |
| Validation set-up | Separate units, options (a) or (b) | Separate staff in one unit, with the safeguards in RTS-AM Art. 10(4) for IRB |
| MRC | Stand-alone committee | Standing agenda item of an existing risk committee |
| Tiers | Three | Two (combine Tiers 2 and 3) |
| Full validation, non-IRB | 1 / 2 / 3 years | 2 / 3 years, with an annual performance check |
| Reporting | Quarterly and half-yearly | Half-yearly and annual |
| Model risk capital | Model-level ranges | Qualitative assessment with a simple buffer |

~ Some requirements cannot be simplified for an institution that uses the IRB approach: independence of validation, annual back-testing, annual review of estimates, annual audit review, and approval by the Management Body or its designated committee.

## Appendix I. Implementation plan

~ An institution that introduces this framework can plan for about 18 months. The sequence matters: without an inventory, tiering and planning have no basis.

| Phase | Months | Main steps | Result |
|---|---|---|---|
| 1. Mandate | 0 to 3 | Approve the framework and appetite, set up the MRC, appoint the Head of MRM, analyse gaps against the requirements register | Governance in place |
| 2. Transparency | 2 to 6 | Collect all models, assign owners, complete inventory records, assign provisional tiers | Complete inventory |
| 3. Standards | 4 to 9 | Issue level 2 standards, templates and thresholds; start training | Standards in force |
| 4. Backlog | 6 to 15 | Validate unvalidated models by tier, review all overlays, merge findings registers | No Tier 1 model without validation |
| 5. Steering | 9 to 15 | Calculate KRIs, produce the first scorecards and the first report to the Management Body | Reporting established |
| 6. Assurance | 15 to 18 | First annual model risk assessment, ICAAP link, review by Internal Audit | Framework in regular operation |

~ **Transitional rule:** models in use on the date of approval may continue to be used if they are registered within six months. Tier 1 models without a valid validation are validated within 12 months, others within 24 months. This rule does not affect existing legal obligations, in particular for IRB models.

## Appendix J. Regulatory sources, open points and changes

### J.1 Sources and abbreviations

| Key | Source | Level |
|---|---|---|
| CRR | Regulation (EU) No 575/2013, consolidated 26 June 2026 | Law |
| CRD | Directive 2013/36/EU, consolidated 11 July 2026 | Law (national transposition) |
| RTS-AM | Delegated Regulation (EU) 2022/439, IRB assessment methodology | Law |
| AIA | Regulation (EU) 2024/1689 (AI Act), consolidated 27 July 2026 | Law |
| EBA-PDLGD | EBA Guidelines on PD estimation, LGD estimation and defaulted exposures | Expectation |
| EBA-DOD | EBA Guidelines on the definition of default | Expectation |
| EBA-LOM | EBA Guidelines on loan origination and monitoring (EBA/GL/2020/06) | Expectation |
| EBA-ECL | EBA Guidelines on credit risk management and ECL accounting (EBA/GL/2017/06) | Expectation |
| EBA-ST | EBA Guidelines on institutions' stress testing (EBA/GL/2018/04) | Expectation |
| EBA-IG | EBA Guidelines on internal governance, 2026 version (**not yet applicable**, see Section J.3) | Expectation |
| EBA-SREP | EBA Guidelines on SREP (EBA/GL/2026/06), applicable from 1 January 2027 | Expectation (for supervisors) |
| ECB-IM GT | ECB guide to internal models, June 2026, overarching principles chapter | Expectation (SI) |
| ECB-IM CR | ECB guide to internal models, June 2026, credit risk chapter | Expectation (SI) |
| ECB-ICAAP | ECB guide to the ICAAP, July 2026 | Expectation (SI) |

### J.2 Texts not used as a source

~ The following texts are relevant but were not reviewed for this framework. An institution that adopts it must check them directly:

- Delegated Regulation (EU) No 529/2014 on changes to the IRB approach;
- the EBA supervisory handbook on the validation of IRB rating systems;
- DORA (Regulation (EU) 2022/2554) and the EBA guidelines on outsourcing and third-party risk;
- the ECB guide on risk data aggregation and risk reporting;
- IFRS 9 itself; only the EBA guidelines on expected credit losses were used;
- national law that implements CRD, and guidance of national supervisors;
- data protection and consumer credit law on automated decisions.

~ Basel and non-EU guidance was deliberately not used as a source of requirements.

### J.3 Rules that change around the reference date

| Rule | Status on 1 January 2027 | What to do |
|---|---|---|
| EBA SREP guidelines (EBA/GL/2026/06) | Apply from 1 January 2027 | Used in this framework |
| EBA internal governance guidelines, 2026 version | **Not yet applicable.** They apply two months after publication in all EU languages. The 2021 version (EBA/GL/2021/05) stays in force until then. | See Section J.4 |
| CRD | Consolidated version of 11 July 2026 used. EUR-Lex also lists a version dated 11 January 2027. | Check the changes against the articles cited here |
| AI Act, Annex III high-risk requirements | Apply from 2 December 2027 | Classify models now; plan for Section 28.4 |

### J.4 Internal governance guidelines: 2026 and 2021 paragraphs

~ The 2026 paragraphs cited in this framework have direct equivalents in the 2021 guidelines, so the requirements hold under both versions.

| Topic | 2026 para. | 2021 para. |
|---|---|---|
| Management body responsibilities | 23 | 22 |
| Reports on major deficiencies | 167 | 151 |
| Independent review of the risk framework | 171 | 155 |
| Validation of purchased models | 174 | 158 |
| Limits of models | 175 | 159 |
| Reporting quality | 177 | 161 |
| Independence of control functions | 191 | 175 |
| Resources of control functions | 193 | 177 |
| Shortcomings of risk models | 206 | 192 |
| Audit of internal models | 231 | 219 |
| Follow-up of audit recommendations | 236 | 224 |

## Appendix K. Requirements register

~ The codes in the basis lines, such as GOV-02, refer to the separate requirements register. It lists each requirement with its type, model scope, institution scope and source. The traceability matrix provides the same information as a table that can be filtered. Both are intended for gap analyses, audits and regulatory change management.
