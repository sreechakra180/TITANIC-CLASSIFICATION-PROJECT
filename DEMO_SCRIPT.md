# Demo script: TitanicPredictor

Video: [watch the video](https://sreechakra180.github.io/project-videos/titanic-classification-project/) (3:23, 1080p)

| Time | On screen | Narration |
|---|---|---|
| 0:00 | Can a hundred trees beat one sentence? | The sentence is, all women survive. It is right for seventy eight percent, and my model is only a few points better. |
| 0:08 | Who survived the Titanic? | Almost everyone who learns machine learning meets this data. It has eight hundred ninety one passengers. |
| 0:15 | Who survived the Titanic? | The question is easy to understand: from seven facts, can you tell who survived? |
| 0:21 | What it can do | These are the main features. Most-frequent imputation for Age and Embarked. Label encoding for Sex and Embarked. |
| 0:30 | What it can do | Also: 80/20 split with a fixed random seed. Per-class precision, recall and F1 report. |
| 0:38 | Architecture | The table is read, and gaps are filled with the most common value. |
| 0:43 | Architecture | Words become numbers, and a fifth of the passengers is kept for the test. |
| 0:48 | One run, step by step | Here is one run, step by step. Read titanic.csv and keep eight columns. Fill missing Age and Embarked values with the most frequent value. Encode the two text columns as integers. |
| 1:02 | One run, step by step | Then: split 80/20 with random_state=42 and fit 100 trees. Print the classification report for the held-out rows. |
| 1:12 | The data | Each row is a person. The first column is the answer, one means survived. |
| 1:19 | Filling the gaps | Many ages are missing. They all get the same, most common value. |
| 1:24 | Filling the gaps | Male and female become zero and one. |
| 1:28 | Training | The test passengers are put aside. The fixed number makes the split repeatable. |
| 1:34 | Training | A random forest asks one hundred decision trees, and takes the majority. |
| 1:39 | The result | Eighty two percent of the new passengers are right. |
| 1:43 | The result | The model finds seventy four percent of the survivors. |
| 1:47 | Is that good? | A number needs a comparison. One rule, all women survive, already gets seventy eight percent. |
| 1:54 | Is that good? | And the model knows its own passengers almost by heart: ninety eight percent. So it learns too many details. |
| 2:02 | Two better choices | Limit the depth of the trees to five. In my test with five rounds, that was a little better. |
| 2:09 | Two better choices | And fill a missing age by the title in the name. A Master is a boy, a Mrs is an adult. |
| 2:16 | Design choices | Why is it built this way? Random forest. works on mixed-scale features without normalisation. |
| 2:24 | Design choices | Another choice: fixed seed. the printed metrics are reproducible. |
| 2:29 | Design choices | And one more: one script rather than a package. the pipeline is short enough to read top to bottom. |
| 2:37 | Size and tools | It is built with Python, pandas, scikit-learn and RandomForest. |
| 2:41 | Size and tools | In total, it has about 28 lines of code in 4 files. There are no automated tests yet. |
| 2:49 | What a reviewer should know | The gaps are filled before the split. So the test passengers have a small influence. It should be the other way round. |
| 2:58 | What a reviewer should know | One test with one hundred seventy nine people is small. Four people more or less are already two percent. |
| 3:05 | Run it yourself | To run it yourself, there are two commands. You find them in the README. |
| 3:11 | Run it yourself | Its status today: completed, runs end to end on the bundled dataset. |
| 3:16 | Closing card | Next: a pipeline, five rounds of testing, and the simple rule beside each result. |

<!-- detailed-video:end -->
