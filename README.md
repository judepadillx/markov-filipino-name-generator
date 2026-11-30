# Markov Filipino Name Generator

A Python program that learns letter patterns from a list of Filipino first names and generates new names that sound plausible but are not simply copies of the list. It is modeled on a [video](https://www.youtube.com/watch?v=uQRJZkmm6XQ) that uses Markov chains for procedural name generation. This project adapts the idea to Filipino first names.

## Problem Statement

How can we generate new, believable Filipino first names without 

- producing random letter strings, or; 
- repeating names from an existing list? 

The method must learn statistical patterns from real names and must not require hand-written phonetic rules.

## Limitation

- **Dearth of Data Corpus.** The list in `filipino_given_names.csv` contains only about a thousand name entries. 
- **Data Scarcity.** There is a relatively small open-source databases for Filipino names. The PSA only publishes top-10 lists openly, which is why a self-compiled list is needed.
- **Source Homogeneity.** The list of names came from one source only.

## Set Up

### Create and Activate a Virtual Environment

This keeps the project's packages separate from your system Python, so installing here can't break anything else.

**1. Create Environement**

```bash
py -m venv .venv
```

**2. Activate Environment**

```bash
.venv\Scripts\activate
```

**3. Validate Set up**

```bash
python -m pip --version
```

### Install Dependencies

This ensures all third-party extension exists in your system.

```bash
python -m pip install -r requirements.txt
```

## Generating Names

To generate a list of name, run `generation_cli`.

```bash
py generation_cli.py
```

You will be prompted for:

- **Context Length (k).** The number of characters in a token the model considers when generating the next letter for a name.
- **No. of Names to Generate (n)**. The amount of names the model should draw.
- **Random Seed.** A random seed to reproduce the environment run.

Results are saved in `/results/generated_names`.

### Sample Result

```txt
SETTINGS
Context Length = 2
No. of Generated Names = 1
Random Seed = 42

GENERATED NAMES
maididelin
```

## Testing

Run this command to validate test cases.

```bash
python -m unittest discover -s tests -v
```
