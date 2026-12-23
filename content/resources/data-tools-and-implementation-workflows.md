---
description: >-
  A practical workflow for assembling parcel baselines, choosing modelling tools
  and evaluating complete local shifts to a land value tax.
---

# Data, tools and implementation workflows

A practical land value tax proposal needs a reproducible path from parcel records to assessments, tax bills and an evaluation plan. A map or a model is useful when its inputs, assumptions and limits can be inspected.

## Build the baseline

Connect parcel identifiers and boundaries to taxable interests, site characteristics, restrictions, sales, existing assessments and actual liabilities. Record dates and sources. Identify missing data, multi-parcel transactions, related-party sales and changes to boundaries or buildings.

Keep a versioned baseline so that reviewers can distinguish a changed assumption from a changed dataset. Protect personal information while publishing enough method and aggregate evidence for scrutiny.

## Tools for different tasks

| Tool or study                                                                         | Useful role                                                                      | What it does not establish                                                            |
| -------------------------------------------------------------------------------- | -------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------- |
| [OpenAVMKit](https://www.openavmkit.com/)                                        | Open-source mass appraisal, data preparation, modelling and assessment reporting | Automatic accuracy of a particular land component or legal compliance of a local roll |
| [LVTShift](https://github.com/Center-for-Land-Economics/LVTShift)                | Exploring parcel-level tax shifts                                                | Future construction, rent or household responses from bill arithmetic alone           |
| [CivicMapper](https://www.civicmapper.org/)                                      | Communicating spatial patterns and local scenarios                               | That a visually striking pattern identifies a causal effect                           |
| [Welsh valuation research](https://www.gov.wales/testing-land-valuation-methods) | Comparing tested approaches and their data requirements                          | A universal best method for every jurisdiction                                        |

The Center for Land Economics' [Cincinnati](https://landeconomics.org/reports/cincinnati-report), [Spokane](https://landeconomics.org/reports/spokane-report) and [Baltimore](https://landeconomics.org/reports/baltimore-report) reports offer examples of policy modelling and assessment analysis. Read their assumptions before transferring conclusions to another place.

## Model a complete budget change

For a simple revenue-neutral shift, divide the target revenue by the covered assessed land base to obtain an initial uniform rate. Then recalculate for exemptions, relief, collection losses and administration. If the base depends on the tax-induced sale-price response, make the calculation internally consistent rather than treating the original base as fixed.

Show the existing bill, proposed bill and net change. Link the result to the people affected. Property records alone may omit income, debts, tenancies and access to public benefits.

Keep two totals for each period. First reconcile bills issued with credits, payments received, amounts still due and debts written off. Then deduct the money spent administering the scheme and servicing any borrowing. Record cash drawn from reserves separately from recurring receipts. The [same gross bills](../policy-design-and-transition/setting-rates-replacing-taxes-and-using-revenue.md#calculate-the-rate-from-the-covered-base) can leave a service short of money.

For a sale, record the interest transferred, the person or organisation controlling it before and after the sale and any rights retained by the seller. Use independent checks on a sample of ownership changes. Recording six purchases by six companies can conceal the acquisition of all six sites by one group. [Compare the next purchase](../problems-with-current-land-arrangements/rising-land-prices-inheritance-and-inequality.md#can-rent-buy-the-next-site) with what the same owner could have afforded under the earlier rule.

## Test assumptions and implementation

Vary assessment errors, rates, exemptions, phase-in schedules and price assumptions. Report concentrated losses as well as averages. The [model-town example](../evidence-and-worked-examples/a-model-town-tax-bills-land-prices-and-sensitivity-tests.md) demonstrates the calculation logic without claiming to forecast a real city.

Prepare sample notices, correction procedures, staffing and an appeals budget before bills depend on the model. Before changing the rules, record assessments, appeals, arrears, sales, rents, construction and who benefits.

Use [the evidence page](../evidence-and-worked-examples/evidence-register-and-research-priorities.md) to distinguish a calculated scenario from a behavioural prediction or an observed result.

Use separate records for plots, rights, people, bills and payments. A household can move while its old home keeps the same identifier. Keep access to personal records limited and publish results in groups large enough to protect individuals. [Follow households that move](../choosing-a-reform/how-would-we-know-it-worked.md) as well as the places they leave. A change in the average for a neighbourhood can conceal losses for its original residents.

## Reproducing a valuation change

Freeze the sales, exclusions, rights register, improvement estimates, model version and valuation date. Rerun the last published method, then change one input at a time. Retain a separate test district and later sale period. Publish error ranges and unresolved interactions alongside the [corrected bills](../superintelligence-and-land/checking-an-assessment.md), withholding private records while allowing independent inspection.
