# PLTV Simulator

A Monte Carlo power simulator for the Penn Leads the Vote email experiment (STAT 4920). It runs a 2×2 design (social charge × civic charge in the subject line) across Penn's 13 college houses and counts how often the analysis finds each effect.

The whole app is one file, `index.html`. It has no build step and no dependencies beyond the Inter and Space Grotesk web fonts. Open it in a browser.

## What it does

1. **Start:** run one experiment. Assumptions (baseline rate, effect sizes, house-to-house SD, voting chance, significance level, seed) sit under "Change the assumptions".
2. **Sending:** the four emails go out to the four house groups.
3. **Overview:** registrations by email, group and house.
4. **Analysis:** effects from the four rates, then a logistic regression with standard errors clustered by house.
5. **Conclusion:** repeats the experiment (default 1,000 times, in five independent runs) to estimate power for registration and for voting, plus a false-positive check with all true effects set to zero.

## Model

- 5,884 students in 13 houses, split into 4 groups. Each group gets one email, assigned at random.
- Registration chance per email: `p = base + ½·eS·S + ½·eC·C + ½·eSC·S·C`, with S and C coded ±1.
- Each house gets a random shift on the log-odds scale (SD 0.1 by default).
- A registrant votes with chance q (0.4 by default). Voting is tested for one election and for several pooled.
- Tests use a logistic regression with house-clustered standard errors, either a t test (12 df) or a normal test.

## Running it on real data

The start screen has two more modes. Both read files inside the browser, so nothing is uploaded anywhere. Opening `index.html` from your own computer is the safest way to use real student data.

- **Plan the experiment.** Upload a roster (`student_id`, `house`, optional `class_year` and `group`). The app splits the houses into four groups (your own column, the groups from the slides, or balanced by size), randomly assigns one email to each group with a seed, checks group size and class-year balance, and produces an assignment file (`student_id,house,group,email,social,civic,subject`) to copy or download.
- **Analyze real results.** Upload one row per student (house, email 1 to 4 or social and civic columns, outcome 1 or 0) or one row per house (with a student count and a registered count). The app validates the file, then shows the same overview and analysis pages, and a conclusion page with 95% confidence intervals, odds ratios, a clustered p-value, and an exact permutation p-value over the 24 possible assignments of emails to groups.

## Caveats

With 13 clusters, clustered standard errors are often too small, and only four units are randomized. The false-positive check on the conclusion page shows how much this inflates the results.

## Hosting on Streamlit Community Cloud

`app.py` embeds `index.html` so the app can run on [Streamlit Community Cloud](https://share.streamlit.io). To run it locally: `pip install -r requirements.txt` and `streamlit run app.py`.

To deploy: sign in at share.streamlit.io with GitHub, choose New app, pick this repository, branch `main`, and main file `app.py`. Uploaded files are read by the browser and never reach Streamlit's servers. Community Cloud puts apps to sleep after a few days without visitors, so the first visit afterward takes a moment to wake it.
