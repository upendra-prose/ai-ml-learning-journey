# Day 4: Python first steps 🐍

Ravi wants the computer to count the fruits in his basket. To do it, he needs 5 Python words:

| Word | In Ravi's world | Code |
|------|-----------------|------|
| print | Say it out loud | `print("Hi")` |
| variable | A box with a name | `name = "Ravi"` |
| list | The basket | `basket = ["mango", "apple"]` |
| loop | Pick each fruit, one by one | `for fruit in basket:` |
| function | Teach a job once, use it forever | `def count_fruits(basket):` |

## Files
- `day04_python_first_steps.ipynb`: the notebook (opens in Google Colab)
- `day04_python_first_steps.py`: the same code as a plain script
- `fruit_basket.csv`: Ravi's basket written down as a small file

## Run it
**Colab:** [Open in Colab](https://colab.research.google.com/github/upendra-prose/ai-ml-learning-journey/blob/main/day04-python-first-steps/day04_python_first_steps.ipynb). In Colab, upload `fruit_basket.csv` from the folder icon on the left before running the last cell.

**Your computer:** `python day04_python_first_steps.py`

Expected output: `{'mango': 3, 'apple': 2, 'banana': 1}`

## Try it yourself
Add `"orange"` to the basket and run again.

Why this matters: every AI does the same thing at a bigger scale. Read data, go one by one, find the pattern.
