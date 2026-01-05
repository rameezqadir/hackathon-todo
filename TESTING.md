# Testing Documentation - Phase I

## Automated Tests

### Running the Test Suite

```bash
python3.13 test_app.py
```

This will run:
- TaskManager CRUD operations tests
- Input validation tests
- Edge case tests

Expected output: All tests should pass with ✅ markers.

## Manual Testing Checklist

### Basic Operations

#### Test 1: Add Task (Title Only)
- [ ] Run application
- [ ] Type `add`
- [ ] Enter title: "Test task"
- [ ] Press Enter (empty description)
- [ ] Verify: Task created with ID 1
- [ ] Verify: Success message displayed

#### Test 2: Add Task (Title + Description)
- [ ] Type `add`
- [ ] Enter title: "Complete homework"
- [ ] Enter description: "Math chapters 5-7"
- [ ] Verify: Task created with ID 2
- [ ] Verify: Description shown in confirmation

#### Test 3: List All Tasks
- [ ] Type `list`
- [ ] Verify: Both tasks displayed
- [ ] Verify: IDs, titles, and statuses shown
- [ ] Verify: Timestamps are formatted correctly

#### Test 4: List Empty (Edge Case)
- [ ] Start fresh application
- [ ] Type `list`
- [ ] Verify: Friendly message shown
- [ ] Verify: No errors

#### Test 5: View Single Task
- [ ] Type `view 1`
- [ ] Verify: Task details displayed
- [ ] Verify: All fields shown (ID, title, description, status, created time)

#### Test 6: View Non-Existent Task
- [ ] Type `view 999`
- [ ] Verify: Error message "Task with ID 999 not found"
- [ ] Verify: No crash

#### Test 7: Update Task Title
- [ ] Type `update 1`
- [ ] Enter new title: "Updated title"
- [ ] Press Enter (keep description)
- [ ] Verify: Title updated
- [ ] Verify: Description unchanged

#### Test 8: Update Task Description
- [ ] Type `update 1`
- [ ] Press Enter (keep title)
- [ ] Enter new description: "New description"
- [ ] Verify: Description updated
- [ ] Verify: Title unchanged

#### Test 9: Update Both Fields
- [ ] Type `update 1`
- [ ] Enter new title: "Both updated"
- [ ] Enter new description: "Both changed"
- [ ] Verify: Both fields updated

#### Test 10: Update Non-Existent Task
- [ ] Type `update 999`
- [ ] Verify: Error message displayed
- [ ] Verify: No crash

#### Test 11: Mark Task Complete
- [ ] Type `complete 1`
- [ ] Verify: Task marked as completed (✓)
- [ ] Verify: Success message shown

#### Test 12: Mark Task Incomplete
- [ ] Type `complete 1` (same task)
- [ ] Verify: Task marked as incomplete (○)
- [ ] Verify: Success message shown

#### Test 13: Complete Non-Existent Task
- [ ] Type `complete 999`
- [ ] Verify: Error message displayed
- [ ] Verify: No crash

#### Test 14: Delete Task (Confirm Yes)
- [ ] Type `delete 1`
- [ ] Verify: Task details shown
- [ ] Type `y` to confirm
- [ ] Verify: Task deleted
- [ ] Verify: Success message shown
- [ ] Type `list`
- [ ] Verify: Task no longer in list

#### Test 15: Delete Task (Confirm No)
- [ ] Type `delete 2`
- [ ] Type `n` to cancel
- [ ] Verify: Cancellation message shown
- [ ] Type `list`
- [ ] Verify: Task still in list

#### Test 16: Delete Non-Existent Task
- [ ] Type `delete 999`
- [ ] Verify: Error message displayed
- [ ] Verify: No crash

### Input Validation Tests

#### Test 17: Empty Title
- [ ] Type `add`
- [ ] Press Enter (empty title)
- [ ] Verify: Error "Title cannot be empty"

#### Test 18: Whitespace-Only Title
- [ ] Type `add`
- [ ] Enter "   " (spaces only)
- [ ] Verify: Error "Title cannot be empty"

#### Test 19: Title Too Long
- [ ] Type `add`
- [ ] Enter 201 character title
- [ ] Verify: Error "Title must be 200 characters or less"

#### Test 20: Title Exactly 200 Characters
- [ ] Type `add`
- [ ] Enter exactly 200 character title
- [ ] Verify: Task created successfully

#### Test 21: Description Too Long
- [ ] Type `add`
- [ ] Enter any title
- [ ] Enter 1001 character description
- [ ] Verify: Error "Description must be 1000 characters or less"

#### Test 22: Description Exactly 1000 Characters
- [ ] Type `add`
- [ ] Enter any title
- [ ] Enter exactly 1000 character description
- [ ] Verify: Task created successfully

#### Test 23: Invalid ID Format
- [ ] Type `view abc`
- [ ] Verify: Error "Please enter a valid number"

#### Test 24: Negative ID
- [ ] Type `view -5`
- [ ] Verify: Error about positive number

#### Test 25: Zero ID
- [ ] Type `view 0`
- [ ] Verify: Error about positive number

### Edge Cases

#### Test 26: Special Characters
- [ ] Type `add`
- [ ] Enter title with emojis: "Buy groceries 🛒"
- [ ] Enter description with symbols: "@home #important"
- [ ] Verify: Characters preserved correctly

#### Test 27: Unicode Characters
- [ ] Type `add`
- [ ] Enter title: "التسوق" (Arabic) or "खरीदारी" (Hindi)
- [ ] Verify: Unicode handled correctly

#### Test 28: Leading/Trailing Whitespace
- [ ] Type `add`
- [ ] Enter "  Trimmed Title  "
- [ ] Verify: Whitespace trimmed in display

#### Test 29: Multiple Tasks ID Sequence
- [ ] Add 5 tasks
- [ ] Verify: IDs are sequential (1, 2, 3, 4, 5)
- [ ] Delete task 3
- [ ] Add new task
- [ ] Verify: New task gets ID 6 (not 3)

#### Test 30: Help Command
- [ ] Type `help`
- [ ] Verify: All commands listed
- [ ] Verify: Clear descriptions

#### Test 31: Unknown Command
- [ ] Type `invalid`
- [ ] Verify: Error message with help suggestion
- [ ] Verify: No crash

#### Test 32: Exit Command
- [ ] Type `exit`
- [ ] Verify: Goodbye message shown
- [ ] Verify: Application closes gracefully

#### Test 33: Ctrl+C Handling
- [ ] Press Ctrl+C
- [ ] Verify: Goodbye message shown
- [ ] Verify: Application closes gracefully

### Performance Tests

#### Test 34: Large Number of Tasks
- [ ] Add 50 tasks
- [ ] Type `list`
- [ ] Verify: All tasks displayed
- [ ] Verify: Response time < 1 second

#### Test 35: Long Task Operations
- [ ] Create task with 200 char title + 1000 char description
- [ ] View the task
- [ ] Update the task
- [ ] Delete the task
- [ ] Verify: All operations complete quickly

## Test Results Recording

Record your test results:

| Test # | Description | Status | Notes |
|--------|-------------|--------|-------|
| 1      | Add task (title only) | ⬜ | |
| 2      | Add task (full) | ⬜ | |
| ...    | ... | ⬜ | |

Status: ✅ Pass | ❌ Fail | ⬜ Not tested

## Bug Reporting Template

If you find a bug:

```
**Bug Title:** [Short description]

**Steps to Reproduce:**
1. Step one
2. Step two
3. Step three

**Expected Result:**
What should happen

**Actual Result:**
What actually happened

**Environment:**
- OS: [Ubuntu 22.04 on WSL 2]
- Python: [3.13.x]
- Date: [YYYY-MM-DD]
```

## Test Coverage Summary

- TaskManager: 100%
- Validators: 100%
- UI Functions: Manual testing
- Error Handling: Manual testing
- Edge Cases: Manual testing

## Regression Testing

Before submitting:

1. Run automated tests: `python3.13 test_app.py`
2. Complete manual checklist (Tests 1-35)
3. Verify all features work
4. Test with demo data: `python3.13 demo_data.py`
5. Record demo video

## Notes

