# Analytics Project: simulations

Simulations and demos used in the MBA (Business Analytics) course Analytics Project, SBM-NMIMS. The home page (`index.html`) lists every simulation by workshop and week, and rebuilds itself whenever a file is uploaded.

## Folders

| Folder | Covers |
|---|---|
| `workshop` | Workshop held before Session 1 |
| `week-01-introduction-and-domains` | Sessions 1-2 |
| `week-02-problem-framing-and-genai-tools` | Sessions 3-4 |
| `week-03-data-requirements-and-proposal` | Sessions 5-6 |
| `week-04-data-engineering-and-eda` | Sessions 7-8 |
| `week-05-modelling-approach-and-sprint-1` | Sessions 9-10 |
| `week-06-unstructured-data-llms-and-sprint-2` | Sessions 11-12 |
| `week-07-validation-explainability-and-interim` | Sessions 13-14 |
| `week-08-deployment-and-prototype` | Sessions 15-16 |
| `week-09-responsible-ai-and-storytelling` | Sessions 17-18 |
| `week-10-final-presentations` | Sessions 19-20 |
| `extras` | Anything that does not belong to one week |

## Adding a simulation after a session

1. Open the folder for that week on GitHub.
2. Choose **Add file**, then **Upload files**, and drop in the `.html` file.
3. Choose **Commit changes**.
4. Wait about a minute. The **Actions** tab shows a green tick when the index has been rebuilt, and the page then lists the new simulation.

The name shown on the page is the `<title>` of the HTML file. If you add `<meta name="description" content="...">` to the file, that text appears underneath. A simulation that needs its own images or scripts can sit in a sub-folder with an `index.html` inside it.

## Changing titles or tags

Open `build_index.py` and edit the `WEEKS` list near the top. Folder names must keep matching the folders in this repository.

## One-time setup

- Settings, then Pages: set the source to **Deploy from a branch**, branch `main`, folder `/ (root)`.
- Settings, then Actions, then General: under Workflow permissions choose **Read and write permissions**.

Files in this repository: `build_index.py` builds the page, `index.template.html` is the page design, `.github/workflows/build-index.yml` runs the build on every upload, and `.nojekyll` makes GitHub Pages serve the files as they are.
