# Demo Video Guide - Phase I

## Requirements

- **Duration:** Maximum 90 seconds (judges watch first 90s only)
- **Format:** Any video format (MP4 recommended)
- **Hosting:** YouTube (unlisted) or Google Drive (public link)
- **Content:** Show all 5 basic features

## Recommended Script (60-90 seconds)

### Introduction (5 seconds)
"Hi, this is my Phase I Todo Console App built with Spec-Driven Development."

### Feature 1: Add Task (10 seconds)
```bash
> add
Title: Buy groceries
Description: Milk, eggs, bread
```
"I can add tasks with title and description."

### Feature 2: List Tasks (8 seconds)
```bash
> list
```
"The list command shows all tasks with their status."

### Feature 3: Add Another + List (10 seconds)
```bash
> add
Title: Call dentist
Description: 
> list
```
"Tasks can have optional descriptions. Here's our updated list."

### Feature 4: Mark Complete (10 seconds)
```bash
> complete 1
> list
```
"I can toggle completion status. Notice the checkmark."

### Feature 5: Update Task (12 seconds)
```bash
> update 2
New title: Schedule dentist appointment
> list
```
"Tasks can be updated with new information."

### Feature 6: View Details (10 seconds)
```bash
> view 1
```
"View command shows complete task details including timestamps."

### Feature 7: Delete Task (12 seconds)
```bash
> delete 2
Are you sure? y
> list
```
"Deletion requires confirmation for safety."

### Spec-Driven Development (10 seconds)
"Built using Spec-Driven Development with:"
- Show `speckit.constitution`
- Show `speckit.specify`
- Show task references in code

### Closing (5 seconds)
"All code maps back to specifications. Repository link in description. Thank you!"

## Recording Tips

### Option 1: Screen Recording
Use any screen recorder:
- **Windows:** Xbox Game Bar (Win + G)
- **Mac:** QuickTime Player
- **Linux:** SimpleScreenRecorder, OBS
- **All platforms:** OBS Studio (free)

### Option 2: Use NotebookLM (Recommended)
As mentioned in hackathon doc:
1. Upload your README.md to NotebookLM
2. Generate audio overview
3. Combine with screen recording
4. More professional narration

### Recording Checklist

Before recording:
- [ ] Clean terminal (clear history)
- [ ] Zoom terminal text (readable in video)
- [ ] Test all commands beforehand
- [ ] Prepare tasks to add
- [ ] Close unnecessary windows
- [ ] Check audio (if narrating)

During recording:
- [ ] Start with welcome message
- [ ] Type slowly and clearly
- [ ] Pause briefly between commands
- [ ] Show each feature working
- [ ] Highlight key features

After recording:
- [ ] Watch full video
- [ ] Check duration (< 90 seconds)
- [ ] Verify all features shown
- [ ] Test link accessibility
- [ ] Add to submission form

## Video Structure Templates

### Template 1: Fast-Paced (90 seconds)
1. Intro (5s)
2. Quick demo of all 5 features (40s)
3. Show specs and code structure (20s)
4. Show spec-to-code mapping (15s)
5. Closing with repository (10s)

### Template 2: Feature-Focused (75 seconds)
1. Brief intro (3s)
2. Add task demo (12s)
3. List tasks demo (8s)
4. Update task demo (12s)
5. Complete task demo (10s)
6. Delete task demo (12s)
7. Show validation (8s)
8. Quick spec overview (10s)

### Template 3: Story-Based (80 seconds)
"Watch me build a todo list from scratch:"
1. Start empty list (5s)
2. Add morning tasks (15s)
3. Complete some tasks (15s)
4. Update a task (12s)
5. Delete finished task (12s)
6. Final list view (8s)
7. Spec-driven process (13s)

## Common Mistakes to Avoid

❌ **Don't:**
- Go over 90 seconds
- Show errors or crashes
- Type too fast (hard to follow)
- Use tiny font
- Include personal information
- Forget to show validation

✅ **Do:**
- Practice beforehand
- Show clear, working features
- Use readable font size
- Demonstrate error handling
- Show spec references
- Keep it concise

## Upload Instructions

### YouTube (Recommended)
1. Go to youtube.com
2. Click "Create" → "Upload video"
3. Select your video file
4. Set visibility to "Unlisted"
5. Add title: "Phase I Todo App - [Your Name]"
6. Copy the link
7. Test link in incognito mode

### Google Drive
1. Upload video to Google Drive
2. Right-click → "Get link"
3. Change to "Anyone with the link"
4. Copy link
5. Test in incognito mode

## Video Checklist

Before submission:
- [ ] Video is under 90 seconds
- [ ] All 5 features demonstrated
- [ ] Audio is clear (if included)
- [ ] Text is readable
- [ ] Link is publicly accessible
- [ ] Video is not unlisted/private
- [ ] Shows spec-driven approach
- [ ] GitHub repo link mentioned

## Example Video Outline

```
0:00 - 0:05   Welcome + Project intro
0:05 - 0:15   Feature 1: Add task
0:15 - 0:23   Feature 2: List tasks
0:23 - 0:35   Feature 3: Update + Complete
0:35 - 0:47   Feature 4: Delete with confirmation
0:47 - 0:57   Show spec files structure
0:57 - 1:12   Show code with task references
1:12 - 1:20   Show constitution principles
1:20 - 1:30   Closing remarks + repo link
```

Good luck with your video! 🎥
```

