# AI Playground
## See. Think. Create. Act.
Beginner IEEE workshop for 11th–12th standard students. All 16 notebooks work independently and are editable. The classroom PC needs a browser, internet and a permitted Google account. Models run on the Colab cloud runtime. No webcam or paid API is required.

## Run the notebooks
Open the [Colab notebook catalogue](COLAB_LINKS.md) and choose an experiment. Each notebook also includes an Open in Colab badge.

## Upload a downloaded notebook
1. Unzip this package.
2. Visit https://colab.research.google.com and sign in.
3. File → Upload notebook → select `00_Getting_Started.ipynb`.
4. Run cells from the top. Open each experiment as a separate notebook.
5. For image/music generation request a free GPU if available. Other activities provide a CPU route.

The organizer confirmed that classroom internet and Google sign-in are available. Recheck access on the actual PCs before the event. Free GPU access is not guaranteed. Do not upgrade or enter payment details for this workshop.

## Suggested live route
Use getting started, object detection, mini chatbot, temperature toy chart, function calling and one real tool-using agent demonstration. Add image generation only when the instructor has rehearsed GPU access. The full collection is intentionally larger than a single session. See `docs/INSTRUCTOR_GUIDE.md` for 60- and 90-minute schedules.

## Full collection
- [Welcome to AI Playground](00_Getting_Started.ipynb) — CPU route
- [Object detection](01_SEE/01_Object_Detection.ipynb) — CPU route
- [Image segmentation](01_SEE/02_Image_Segmentation.ipynb) — CPU route
- [Depth from one photograph](01_SEE/03_Depth_Estimation.ipynb) — CPU route
- [Your small language model](02_THINK/01_Mini_ChatGPT.ipynb) — CPU route
- [Personality playground](02_THINK/02_Personality_Playground.ipynb) — CPU route
- [Temperature laboratory](02_THINK/03_Temperature_Experiment.ipynb) — CPU route
- [Image generation studio](03_CREATE/01_Image_Generation.ipynb) — GPU activity
- [Music generation bonus](03_CREATE/02_Music_Generation.ipynb) — GPU activity
- [Function calling foundations](04_ACT/01_Function_Calling.ipynb) — CPU route
- [A real tool-using language model](04_ACT/02_Tool_Using_Agent.ipynb) — CPU route
- [Customize your school assistant](04_ACT/03_School_Assistant.ipynb) — CPU route
- [Handwritten digit recognition](05_BONUS/Handwriting_Recognition.ipynb) — CPU route
- [A learning grid-world agent](05_BONUS/Reinforcement_Learning.ipynb) — CPU route
- [A chatbot for supplied notes](05_BONUS/Document_Chatbot.ipynb) — CPU route
- [Background removal](05_BONUS/Background_Removal.ipynb) — CPU route

## Supporting files
- `docs/INSTRUCTOR_GUIDE.md`: delivery plan and teaching notes
- `docs/STUDENT_WORKSHEET.md`: activities and exit questions
- `docs/TROUBLESHOOTING.md`: runtime, download and memory fixes
- `docs/REHEARSAL_CHECKLIST.md`: fresh-runtime checks before teaching
- `docs/SOURCES_AND_TERMS.md`: model and asset sources
- `docs/VALIDATION.md`: actual checks and remaining execution limits
- `scripts/configure_github.py`: generate valid Colab links after you provide a real repository

## Repository
https://github.com/milansijo/AI-Workshop

[Open all notebook links](COLAB_LINKS.md). Full Colab model execution remains pending.

## Honest results
This package contains executable experiments, not prefilled model answers. Model notebooks require an instructor rehearsal in fresh Colab runtimes. No inference result or timing is claimed unless recorded in `docs/VALIDATION.md`. A JSON proposal that fails validation is displayed as a failure, not replaced with a simulated success.

Original workshop code and text: prepared for this workshop. Third-party packages, model weights, datasets and sample images retain their own licences and terms. Read the source links before redistribution or other uses. No claim of official IEEE endorsement is made.

## Folder organization
- `deliverables/`: complete workshop ZIP and a PowerPoint copy
- `presentation/`: PowerPoint for teaching
- `docs/`: guides, worksheet and validation notes
- `assets/`: sample notes and prompt cards
- `scripts/`: GitHub link configuration
- `_development/`: build scripts, checks, renders and transfer helpers

All workshop files are contained in this AI Playground folder. The distributable ZIP includes teaching materials; development files stay in `_development/`.
