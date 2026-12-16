![Egypt’s grid emission factor, drawn with a pylon over the Nile by Cairo Tower](grid-cover.png)

# Egypt’s electricity grid emission factor

[بالعربية](README.ar.md) · [Run in Google Colab](https://colab.research.google.com/github/Omarhamdii87/egypt-grid-emission-factor/blob/main/egypt-grid-factor.ipynb) · [Read the notebook](egypt-grid-factor.ipynb) · [Download the two rows](generation.csv)

[Try the two-person exercise](https://omarhamdii87.github.io/egypt-grid-emission-factor/) · [Print the worksheet and answer key](https://omarhamdii87.github.io/egypt-grid-emission-factor/worksheet.pdf)

**Why does the same 500,000 kWh give 194.69 tonnes in one calculation and 224.51 in another?**

I kept the emissions from 56 Egyptian thermal plants fixed at 93,487,828.9 tonnes of CO₂e for 2024/25. I changed only the electricity generation I divided them by. The thermal average leaves out electricity from other sources, so each kWh carries more of that same total.

| What the denominator counts | Generation in GWh | Grams of CO₂e per kWh | Tonnes of CO₂e for 500,000 kWh |
|---|---:|---:|---:|
| All generation | 240,091.40 | 389.38 | 194.69 |
| Thermal generation alone | 208,202.12 | 449.02 | 224.51 |

The 29.82 tonne gap comes entirely from the calculation. Nothing changed at a power plant.

## Check the arithmetic

One tonne per GWh equals one gram per kWh. Divide the tonnes of CO₂e by GWh and round to two decimal places to reproduce the factors on page 3. Multiply that factor by electricity use in kWh and divide by 1,000,000 for tonnes. Both factors include gases beyond CO₂. The published CO₂-only figure of 380.86 g per kWh measures something different.

[Change the number in your browser](https://omarhamdy.com/research/#grid-test) or run the calculation locally using Python 3 and its standard library.

```sh
python grid.py 500000
python -m unittest -v
```

For a comparison over time, first check that both calculations cover the same gases, year and sources of electricity. This exercise shows how the denominator changes the answer. It does not prescribe a factor for a particular reporting framework.

## Source

[Omar Hamdy](https://omarhamdy.com/record/), 7 December 2026. [Which grid emission factor for Egypt? A reconciled open series and a rule for choosing one](https://omarhamdy.com/research/egypt-grid-emission-factor/). [Working paper, page 3](https://omarhamdy.com/research/paper-a-egypt-grid-factor.pdf#page=3). The two rows reproduce the published example. They are not a plant inventory.

[ORCID](https://orcid.org/0009-0007-6613-8968) · [Research and references](https://omarhamdy.com/research/) · [Workshops in English and Arabic](https://omarhamdy.com/speaking/#sessions)
