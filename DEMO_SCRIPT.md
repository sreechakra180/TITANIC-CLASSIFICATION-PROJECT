# Demo script: TitanicPredictor

Video: [watch the video](https://sreechakra180.github.io/project-videos/titanic-classification-project/) (3:04, 1080p)

| Time | On screen | Narration |
|---|---|---|
| 0:00 | Who survived the Titanic? | Almost everyone who learns machine learning meets this data. It has eight hundred ninety one passengers. |
| 0:06 | Who survived the Titanic? | The question is easy to understand: from seven facts, can you tell who survived? |
| 0:12 | What it can do | These are the main features. Most-frequent imputation for Age and Embarked. Label encoding for Sex and Embarked. |
| 0:20 | What it can do | Also: 80/20 split with a fixed random seed. Per-class precision, recall and F1 report. |
| 0:28 | Architecture | The table is read, and gaps are filled with the most common value. |
| 0:32 | Architecture | Words become numbers, and a fifth of the passengers is kept for the test. |
| 0:38 | One run, step by step | Here is one run, step by step. Read titanic.csv and keep eight columns. Fill missing Age and Embarked values with the most frequent value. Encode the two text columns as integers. |
| 0:50 | One run, step by step | Then: split 80/20 with random_state=42 and fit 100 trees. Print the classification report for the held-out rows. |
| 1:01 | The data | Each row is a person. The first column is the answer, one means survived. |
| 1:07 | Filling the gaps | Many ages are missing. They all get the same, most common value. |
| 1:12 | Filling the gaps | Male and female become zero and one. |
| 1:15 | Training | The test passengers are put aside. The fixed number makes the split repeatable. |
| 1:21 | Training | A random forest asks one hundred decision trees, and takes the majority. |
| 1:26 | The result | Eighty two percent of the new passengers are right. |
| 1:29 | The result | The model finds seventy four percent of the survivors. |
| 1:34 | Is that good? | A number needs a comparison. One rule, all women survive, already gets seventy eight percent. |
| 1:40 | Is that good? | And the model knows its own passengers almost by heart: ninety eight percent. So it learns too many details. |
| 1:48 | Two better choices | Limit the depth of the trees to five. In my test with five rounds, that was a little better. |
| 1:54 | Two better choices | And fill a missing age by the title in the name. A Master is a boy, a Mrs is an adult. |
| 2:01 | Design choices | Why is it built this way? Random forest. works on mixed-scale features without normalisation. |
| 2:07 | Design choices | Another choice: fixed seed. the printed metrics are reproducible. |
| 2:13 | Design choices | And one more: one script rather than a package. the pipeline is short enough to read top to bottom. |
| 2:20 | Size and tools | It is built with Python, pandas, scikit-learn and RandomForest. |
| 2:25 | Size and tools | In total, it has about 28 lines of code in 4 files. There are no automated tests yet. |
| 2:32 | What a reviewer should know | The gaps are filled before the split. So the test passengers have a small influence. It should be the other way round. |
| 2:40 | What a reviewer should know | One test with one hundred seventy nine people is small. Four people more or less are already two percent. |
| 2:47 | Run it yourself | To run it yourself, there are two commands. You find them in the README. |
| 2:51 | Run it yourself | Its status today: completed, runs end to end on the bundled dataset. |
| 2:57 | Closing card | Next: a pipeline, five rounds of testing, and the simple rule beside each result. |

<!-- detailed-video:end -->
