# AI Playground

Explore computer vision, language models, generative AI and agents through hands-on experiments in Google Colab. Run a model, change its inputs and see how the output changes.

## Get started

1. Choose an experiment below and click **Open in Colab**.
2. Sign in with your Google account.
3. Select **File > Save a copy in Drive** to keep your own editable notebook.
4. Click **Connect**, then run the code cells from top to bottom using the play button.
5. Change the prompts, images or settings in the experiment and run the relevant cell again.

Each link opens a separate notebook. Your Drive copy and runtime belong to your account, so you can experiment independently and save your own work. Every notebook includes its own setup cells and instructions.

You need a browser, internet access and a Google account. Python and the AI models run in the Colab runtime. No programming experience is required to follow the experiments.

## Choose an experiment

### Start here

| Experiment | What you will try | Runtime | Notebook |
|---|---|---|---|
| Welcome to AI Playground | Learn to run cells and use notebook forms. | CPU or GPU | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/milansijo/AI-Workshop/blob/main/00_Getting_Started.ipynb) |

### SEE

| Experiment | What you will try | Runtime | Notebook |
|---|---|---|---|
| Object detection | Find objects and draw boxes around them. | CPU or GPU | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/milansijo/AI-Workshop/blob/main/01_SEE/01_Object_Detection.ipynb) |
| Image segmentation | Highlight the pixels belonging to each object. | CPU or GPU | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/milansijo/AI-Workshop/blob/main/01_SEE/02_Image_Segmentation.ipynb) |
| Depth from one photograph | Estimate which parts of a photo are nearer or farther. | CPU or GPU | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/milansijo/AI-Workshop/blob/main/01_SEE/03_Depth_Estimation.ipynb) |

### THINK

| Experiment | What you will try | Runtime | Notebook |
|---|---|---|---|
| Your small language model | Ask questions using a small language model. | CPU or GPU | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/milansijo/AI-Workshop/blob/main/02_THINK/01_Mini_ChatGPT.ipynb) |
| Personality playground | Change the assistant's tone using system prompts. | CPU or GPU | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/milansijo/AI-Workshop/blob/main/02_THINK/02_Personality_Playground.ipynb) |
| Temperature laboratory | Explore how temperature affects generated text. | CPU or GPU | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/milansijo/AI-Workshop/blob/main/02_THINK/03_Temperature_Experiment.ipynb) |

### CREATE

| Experiment | What you will try | Runtime | Notebook |
|---|---|---|---|
| Image generation studio | Generate images from text prompts. | GPU | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/milansijo/AI-Workshop/blob/main/03_CREATE/01_Image_Generation.ipynb) |
| Music generation bonus | Generate a short instrumental audio clip. | GPU | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/milansijo/AI-Workshop/blob/main/03_CREATE/02_Music_Generation.ipynb) |

### ACT

| Experiment | What you will try | Runtime | Notebook |
|---|---|---|---|
| Function calling foundations | Call Python tools using structured arguments. | CPU or GPU | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/milansijo/AI-Workshop/blob/main/04_ACT/01_Function_Calling.ipynb) |
| A real tool-using language model | Let a language model propose a tool call. | CPU or GPU | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/milansijo/AI-Workshop/blob/main/04_ACT/02_Tool_Using_Agent.ipynb) |
| Customize an assistant | Customize the data available to an assistant. | CPU or GPU | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/milansijo/AI-Workshop/blob/main/04_ACT/03_School_Assistant.ipynb) |

### More experiments

| Experiment | What you will try | Runtime | Notebook |
|---|---|---|---|
| Handwritten digit recognition | Train a classifier to recognize handwritten digits. | CPU or GPU | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/milansijo/AI-Workshop/blob/main/05_BONUS/Handwriting_Recognition.ipynb) |
| A learning grid-world agent | Train an agent to reach a goal in a grid. | CPU or GPU | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/milansijo/AI-Workshop/blob/main/05_BONUS/Reinforcement_Learning.ipynb) |
| A chatbot for supplied notes | Search supplied notes and generate an answer from passages. | CPU or GPU | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/milansijo/AI-Workshop/blob/main/05_BONUS/Document_Chatbot.ipynb) |
| Background removal | Create a transparent cutout from an image. | CPU or GPU | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/milansijo/AI-Workshop/blob/main/05_BONUS/Background_Removal.ipynb) |

## Runtime tips

For image and music generation, select **Runtime > Change runtime type > T4 GPU** if Colab offers it. Free GPU availability varies. You can continue with the CPU activities when a GPU is unavailable. These experiments use free runtimes and require no paid API key.

Run one model notebook at a time. If the runtime runs out of memory, disconnect and delete it, then reconnect and run the notebook from the top.

## Try your own ideas

Change one setting at a time and compare the results. Keep a note of your input, the setting you changed and what happened. Check factual answers and look for cases where the model makes a mistake.

Download generated images, audio and other files before disconnecting. To keep notebook outputs, save your Drive copy after running the experiment.

## Resources

- [Experiment worksheet](docs/STUDENT_WORKSHEET.md)
- [Prompt ideas](assets/PROMPT_CARDS.md)
- [Sample text for the document chatbot](assets/fictional_workshop_notes.txt)
- [Troubleshooting](docs/TROUBLESHOOTING.md)
- [Workshop slides](presentation/AI_Playground_IEEE_Workshop.pptx)
- [Model and dataset sources](docs/SOURCES_AND_TERMS.md)
