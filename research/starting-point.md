# What did the second order cost?

[Two synthetic cohorts](../data/store.csv) each start with 100 customers and the same acquisition spend. Every repeat buyer places exactly one more order. Gross is sales after discounts and before refunds. Variable costs include product, payment and fulfilment costs. Human intervention is charged at a fictional USD 30 per hour. All amounts cover the whole cohort.

Contribution equals gross less refunds, variable costs, acquisition, human work and model costs. It excludes fixed overhead. Count repeat buyers once and report complaints even when the sale stands.

The input rows are invented to expose a ranking reversal. They are neither customer records nor evidence about the effect of a policy. A useful next step is to write a simulator that gives both policies the same opportunities before any outcomes are visible.
