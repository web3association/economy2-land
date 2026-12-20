---
description: >-
  A practical workflow for assembling parcel baselines, choosing modelling tools
  and evaluating complete local land-tax shifts.
---

# Data, tools and implementation workflows

A practical LVT proposal needs a reproducible path from parcel records to assessments, tax bills and an evaluation plan. A map or a model is useful when its inputs, assumptions and limits can be inspected.

<br>

## Build the baseline

Connect parcel identifiers and boundaries to taxable interests, site characteristics, restrictions, sales, existing assessments and actual liabilities. Record dates and sources. Identify missing data, multi-parcel transactions, related-party sales and changes to boundaries or buildings.

Keep a versioned baseline so that reviewers can distinguish a changed assumption from a changed dataset. Protect personal information while publishing enough method and aggregate evidence for scrutiny.

<br>

## Tools for different tasks

| Resource                                                                         | Useful role                                                                      | What it does not establish                                                            |
| -------------------------------------------------------------------------------- | -------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------- |
| [OpenAVMKit](https://www.openavmkit.com/)                                        | Open-source mass appraisal, data preparation, modelling and assessment reporting | Automatic accuracy of a particular land component or legal compliance of a local roll |
| [LVTShift](https://github.com/Center-for-Land-Economics/LVTShift)                | Exploring parcel-level tax shifts                                                | Future construction, rent or household responses from bill arithmetic alone           |
| [CivicMapper](https://www.civicmapper.org/)                                      | Communicating spatial patterns and local scenarios                               | That a visually striking pattern identifies a causal effect                           |
| [Welsh valuation research](https://www.gov.wales/testing-land-valuation-methods) | Comparing tested approaches and their data requirements                          | A universal best method for every jurisdiction                                        |

The Center for Land Economics' [Cincinnati](https://landeconomics.org/reports/cincinnati-report), [Spokane](https://landeconomics.org/reports/spokane-report) and [Baltimore](https://landeconomics.org/reports/baltimore-report) reports offer examples of policy modelling and assessment analysis. Read their assumptions before transferring conclusions to another place.

<br>

## Model a complete budget change

For a simple revenue-neutral shift, divide the target revenue by the covered assessed land base to obtain an initial uniform rate. Then recalculate for exemptions, relief, collection losses and administration. If the base depends on the tax-induced sale-price response, make the calculation internally consistent rather than treating the original base as fixed.

Show the existing bill, proposed bill and net change. Distinguish property-level results from household outcomes: a parcel file alone may not reveal income, debts, rental arrangements or who receives public benefits.

<br>

## Test assumptions and implementation

Vary assessment errors, rates, exemptions, phase-in schedules and price assumptions. Report concentrated losses as well as averages. The [model-town example](../evidence-and-worked-examples/a-model-town-tax-bills-land-prices-and-sensitivity-tests.md) demonstrates the calculation logic without claiming to forecast a real city.

Prepare sample notices, correction procedures, staffing and an appeals budget before bills depend on the model. Record outcome measures before implementation: assessments, appeals, arrears, sales, rents, construction and distribution.

Use [the ](../evidence-and-worked-examples/evidence-register-and-research-priorities.md)evidence page to distinguish a calculated scenario from a behavioural prediction or an observed result.
