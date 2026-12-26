# DoseMaster AI-Quiz

DoseMaster AI-Quiz builds balanced radiotherapy quizzes by profession and difficulty, with answer keys and explanations in multiple languages.

> **For education only.** This material is not clinical decision support. AI-assisted questions, answers and explanations are drafts for physician review. They cannot replace clinical judgment or local protocols. Do not enter patient data.

I developed DoseMaster for radiation oncologists, medical physicists, radiation therapists and dosimetrists. Each question has four choices, a key, an explanation and source information. The bank includes topics such as contouring, radiobiology, treatment planning and quality assurance.

This repository contains **3,132 original questions in Brazilian Portuguese** and **23,032 translations**. It includes an offline Python example that assembles a balanced quiz from the existing bank. The web version on [Radioterapia.ai](https://radioterapia.ai/) also uses AI to draft new questions on a requested topic.

## Try a quiz

Use Python 3.10 or later. Download or clone this repository and run the following commands in its root directory. No packages, API keys or network connection are needed.

```sh
python quiz.py --language en --role medico --count 6 --seed 42
python quiz.py --language es --role fisico --count 12
python quiz.py --language pt-BR --role tecnologo --count 9
```

The questions appear first, followed by the answer key and explanations. Use `--role medico` for radiation oncology, `fisico` for medical physics or `tecnologo` for radiation therapy and dosimetry.

The example filters by profession and available translations. It draws questions without replacement across beginner, intermediate and expert levels. If one level runs out, the others fill the remaining slots. It shuffles the choices and remaps each key so the number of correct answers at any two positions differs by at most one.

## Language coverage

**Brazilian Portuguese is the reference text.** All eleven translations are machine-generated and have not undergone native-speaker review. The reader uses only questions available in the requested language. Medical physics questions are available in Portuguese and Spanish only.

| Language | Code | Questions | File |
| --- | --- | ---: | --- |
| Brazilian Portuguese | pt-BR | 3,132 | [Original bank](data/DoseMaster_DataSet_v3.0.json) |
| Spanish | es | 3,132 | [Spanish](data/i18n/questoes.es.json) |
| English | en | 1,920 | [English](data/i18n/questoes.en.json) |
| French | fr | 2,100 | [French](data/i18n/questoes.fr.json) |
| German | de | 2,120 | [German](data/i18n/questoes.de.json) |
| Italian | it | 2,160 | [Italian](data/i18n/questoes.it.json) |
| Simplified Chinese | zh-CN | 1,960 | [Simplified Chinese](data/i18n/questoes.zh-CN.json) |
| Japanese | ja | 1,920 | [Japanese](data/i18n/questoes.ja.json) |
| Korean | ko | 1,880 | [Korean](data/i18n/questoes.ko.json) |
| Polish | pl | 1,860 | [Polish](data/i18n/questoes.pl.json) |
| Arabic | ar | 2,000 | [Arabic](data/i18n/questoes.ar.json) |
| Bengali | bn | 1,980 | [Bengali](data/i18n/questoes.bn.json) |

## Reading the files

The Portuguese bank has three sections, `medico`, `fisico` and `tecnologo`. Some questions serve more than one profession. Filter by the `perfis` array to include every eligible question. The singular `perfil` records the original audience.

Join each translation to the Portuguese question by `id`. A translation supplies `pergunta` (question), `opcoes` (choices) and `explicacao` (explanation). Read choice keys in the order `0`, `1`, `2`, `3`. The zero-based answer index `correta`, difficulty, topic and references come from the original record. The source files retain their original ordering.

## Verification

Run `python -m unittest -v` to check the data structure, question IDs, translations, sampling and answer remapping. These checks cover software behavior. Review the medical content, sources and translations independently.

## Author and license

[Henrique Braga](https://github.com/drhenriquebraga), radiation oncologist in Rio de Janeiro, Brazil.

The Python example is available under [Apache 2.0](LICENSE). The question bank and translations are published separately from the code license. See [NOTICE](NOTICE).
