# Comparable investment calculations
Set currency, horizon, start date, tax basis and comparator. Identify the evidence behind each amount. Show editable inputs and substitutions. Never fill unknown costs with zero. State excluded items. Compare the same accepted volume, quality and period. Separate full option costs from incremental cash flows versus the comparator.

Total ownership cost = purchase + setup + integration + migration + training + change + recurring licence, support, security and maintenance across the horizon + exit costs less evidenced residual proceeds. Count each once. Show internal staff resource time separately from new cash. Include procurement, downtime, ramp and remaining liabilities. For differing lives, discounting, financing or complex tax request finance review.

Cash savings need an actually removable payment and effective date. Show avoided future commitments separately with their counterfactual. Additional sales contribute only incremental revenue minus incremental variable costs. Do not count gross sales, retained payroll or the same displaced spend twice. Compare either full option costs or incremental costs and displaced payments, never both together.

Capacity hours = accepted units × eligible share × actual take-up × difference in minutes per accepted unit / 60 less extra support hours. Include checking, rework, failures and fallback once. Keep negative results. Identify usable hours, destination, demand and owner. Allocate each hour once. If a contract can only be cancelled in blocks, verify schedule and cancellation terms. No cash claim from released time alone.

For supported cash flows, initial spend I, monthly incremental outflows C and realised or evidence-backed forecast benefits B:
- Over N months total cash cost = I + sum C. Net = sum B minus total cost. Simple undiscounted ROI = 100 × net / total cost. Undefined at zero cost. State horizon and basis.
- Start at −I, add B minus C each month. Report first non-negative period and later reversals. For steady positive monthly net, round I/(B−C) up to whole months. Don't extrapolate past known terms. Break-even average benefit = total cost/N. Divide by evidenced unit contribution for required volume, rounding up.
- If uncertain, compare conservative, central and optimistic cases using supplied ranges only. Vary start, adoption, price or volume. If evidence is insufficient, show the threshold that must be met and what to measure. A hypothetical calculation is never proof.

Optional [local checker](../scripts/cash.py) uses Python 3 for non-negative cash amounts. Arguments are upfront incremental spend then monthly cost, benefit pairs in order. Example: python cash.py 200 50 150 50 150. No buyer input format required. The assistant may use it with supported figures. It prints exact fractions. Translate them into money and percentages. Without code show the arithmetic above. It cannot establish whether evidence is credible.
