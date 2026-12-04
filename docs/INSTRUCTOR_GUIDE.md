# Instructor guide
## Audience and setup
11th–12th students with beginner coding knowledge. Students have basic PCs. Use English notebook instructions and explain terms aloud. Students can work in pairs if bandwidth or accounts are limited. The organizer confirmed internet and Google sign-in access on the classroom PCs. Recheck access during rehearsal.

The files contain 16 activities. Teach a selected route, then distribute the entire collection. Do not ask beginners to copy long code. They run setup, edit a form and observe the result.

## 60-minute route
| Minutes | Activity | Instructor action |
|---|---|---|
| 0–8 | Welcome and Colab | Open getting started, run name form, explain cloud execution |
| 8–20 | Object detection | Compare thresholds on the same picture and ask for a missed object |
| 20–33 | Small chatbot | Change prompt, verify one answer, expose one limitation |
| 33–38 | Temperature chart | Run toy probabilities without loading another model |
| 38–48 | Direct function calls | Show JSON and exact calculator output |
| 48–55 | Real model agent demo | Instructor shows proposal, validation, tool result and summary |
| 55–60 | Exit challenge | Design one useful assistant and identify its tools |

## 90-minute route
| Minutes | Activity | Instructor action |
|---|---|---|
| 0–10 | Welcome and Colab | Confirm everyone can execute one cell |
| 10–25 | Vision | Detection first, then segmentation or depth as a demonstration |
| 25–43 | Think | Chatbot, personality and temperature with verification |
| 43–58 | Create | Rehearsed image generation or prompt-design activity if no GPU |
| 58–78 | Act | Manual JSON call followed by real model selection and tool execution |
| 78–85 | Team challenge | Change fictional timetable or design a new tool |
| 85–90 | Recap and take-home | Share files and collect exit answers |

These are planned allocations, not measured runtime promises. Downloads and questions can consume the buffer. Keep music, document chatbot, RL, handwriting and background removal as take-home activities unless you extend the session.

## Teaching script
Opening: “Today you will change the inputs to real AI models. Predict what will happen before pressing Run.”

Colab: “The PC shows the notebook. The calculations run on a cloud computer. A slow PC can still participate if the browser and network work.”

Vision: “The box tells us where a supported object might be. The confidence threshold decides which predictions we keep. It does not make the model learn again.” Ask: Why might a mirror fool the model?

Think: “The model predicts the next token using patterns it learned earlier. A clear answer can still be wrong.” Verify a factual answer with the teacher or an authoritative source. Ask: What would you check before using an AI answer in an assignment?

Create: “The seed controls the starting randomness. Keep it fixed to compare a change in the prompt.” Ask teams to describe Kerala in 2100 with subject, environment, style, lighting and composition.

Act: “The language model proposes a call. Our Python program decides which functions are allowed, checks the arguments and runs the function.” Show 125 × 48 = 6000 as the exact tool result. The model’s summary can still be wrong. If JSON fails, inspect it with the class as a real limitation.

Closing: “Which capability would your assistant need? What facts or tools would you provide? How would you check a wrong result?”

## Practical delivery
Open only the notebooks you will teach. Rehearse setup before the event and keep the instructor’s demonstrations ready. Colab may disconnect idle sessions, so preloading is not a guarantee. Do not attempt to keep a bank of free GPU sessions alive. Let students run lighter CPU tasks while you demonstrate GPU tasks if available.

Save real outputs during rehearsal for fallback discussion. The package does not include fabricated model screenshots or audio. If a model fails during the event, use the toy temperature chart, digit classifier, RL grid or direct Python tools, and label the switch clearly.

Avoid uploading faces, school records or private documents. Use the supplied fictional text and the linked street image, or teacher-approved pictures. Do not present fictional school events as real announcements.
