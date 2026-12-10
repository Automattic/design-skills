---
name: design-avatar
description: "Create a terminal ASCII avatar from a supplied image or a personalized name card from a name and optional username. Use when someone asks for a terminal portrait, ASCII avatar, or designer name card. Accepts uploaded images, local image paths, or an image URL the user provides."
compatibility: "Name cards work in chat. Image conversion uses Python 3.9+ and Pillow, with file access and a terminal. Downloading a supplied image URL requires network access."
---

# Design Avatar

Create a terminal-friendly avatar or a name card from the user's request. Display the result in a fenced code block so spacing is preserved.

## 1. Identify the input

Accept a name, username, image attachment, local image path, or image URL supplied by the user. Reuse information already provided.

If the user says "me" and their name or image is unknown, ask what name or image to use. When several people could match a name, ask which one they mean. Avoid choosing an unrelated profile image from a name search.

## 2. Choose the output

For an image input, use the conversion script below when local execution is available. For a name or username without an image, create a name card. If the user specifically wants their image converted but the file cannot be accessed, explain the gap and ask for an upload or offer a name card.

A supplied URL can be downloaded with the current agent's available tools. Save it as a local image before conversion. If the URL is inaccessible, request an upload. The bundled converter reads a local file.

## 3. Convert an image

Resolve `scripts/` from this skill's installed folder. Run the converter in a Python environment with the dependencies in `scripts/requirements.txt` installed. If Pillow is missing, create a virtual environment in a temporary or scratch folder rather than the user's project, unless they ask otherwise, and install the requirements there:

```bash
python3 -m venv <temp-folder>/avatar-venv
<temp-folder>/avatar-venv/bin/pip install -r <skill-folder>/scripts/requirements.txt
<temp-folder>/avatar-venv/bin/python <skill-folder>/scripts/image_to_ascii.py <image-file> --width 60
```

Use a width from 8 to 160 characters. The script handles image orientation and transparency and limits portrait height for terminal display. Animated inputs use their first frame. By default, dark areas of the image become dense characters, which reads correctly on a light background. Add `--invert` for a dark terminal background. If the user has not said which they use, ask, or show the default and offer the inverted version.

Copy the returned art verbatim into a fenced code block. If the converter fails, read its error. Use a valid local image and the documented dependencies when available. If conversion remains unavailable, explain that and offer a name card. Preserve the supplied image file.

## 4. Create a name card

Use the name or username the user supplied. Include a decorative text border, a readable first name, and their username or role when known. Use block lettering only when it remains legible at the chosen width. Keep the card narrow enough for a terminal or chat window.

Ask for a preferred name when only an ambiguous email or profile label is available. Include personal facts only when the user supplied them or they were verified from a source the user chose.

## Output

Display the art inline in a fenced code block, with a short label identifying it as an image-derived avatar or a name card. If a local file was created for the user, provide its actual path or download link after saving succeeds.
