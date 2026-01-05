"""
Manual testing script for Todo Console App
[Task]: T-016
[From]: speckit.plan §4
"""

import sys
sys.path.insert(0, 'src')

from task_manager import TaskManager
from utils import validate_title, validate_description, validate_id


def test_task_manager():
    """Test TaskManager operations."""
    print("Testing TaskManager...")
    
    tm = TaskManager()
    
    # Test add_task
    task1 = tm.add_task("Buy groceries", "Milk, eggs, bread")
    assert task1["id"] == 1
    assert task1["title"] == "Buy groceries"
    assert task1["description"] == "Milk, eggs, bread"
    assert task1["completed"] == False
    print("✓ add_task works")
    
    # Test add another task
    task2 = tm.add_task("Call dentist")
    assert task2["id"] == 2
    assert task2["description"] == ""
    print("✓ add_task with empty description works")
    
    # Test get_all_tasks
    tasks = tm.get_all_tasks()
    assert len(tasks) == 2
    print("✓ get_all_tasks works")
    
    # Test get_task_by_id
    task = tm.get_task_by_id(1)
    assert task["title"] == "Buy groceries"
    print("✓ get_task_by_id works")
    
    # Test get_task_by_id with invalid ID
    task = tm.get_task_by_id(999)
    assert task is None
    print("✓ get_task_by_id returns None for invalid ID")
    
    # Test update_task
    success = tm.update_task(1, title="Buy groceries and fruits")
    assert success == True
    task = tm.get_task_by_id(1)
    assert task["title"] == "Buy groceries and fruits"
    print("✓ update_task works")
    
    # Test update_task with description only
    success = tm.update_task(1, description="Updated description")
    assert success == True
    task = tm.get_task_by_id(1)
    assert task["description"] == "Updated description"
    print("✓ update_task description only works")
    
    # Test toggle_complete
    success = tm.toggle_complete(1)
    assert success == True
    task = tm.get_task_by_id(1)
    assert task["completed"] == True
    print("✓ toggle_complete to True works")
    
    # Test toggle_complete again
    success = tm.toggle_complete(1)
    assert success == True
    task = tm.get_task_by_id(1)
    assert task["completed"] == False
    print("✓ toggle_complete to False works")
    
    # Test delete_task
    success = tm.delete_task(2)
    assert success == True
    tasks = tm.get_all_tasks()
    assert len(tasks) == 1
    print("✓ delete_task works")
    
    # Test delete_task with invalid ID
    success = tm.delete_task(999)
    assert success == False
    print("✓ delete_task returns False for invalid ID")
    
    print("\n✅ All TaskManager tests passed!\n")


def test_validators():
    """Test validation functions."""
    print("Testing validators...")
    
    # Test validate_title - valid
    is_valid, error = validate_title("Valid title")
    assert is_valid == True
    print("✓ validate_title accepts valid input")
    
    # Test validate_title - empty
    is_valid, error = validate_title("")
    assert is_valid == False
    assert "empty" in error.lower()
    print("✓ validate_title rejects empty string")
    
    # Test validate_title - whitespace only
    is_valid, error = validate_title("   ")
    assert is_valid == False
    print("✓ validate_title rejects whitespace only")
    
    # Test validate_title - too long
    long_title = "x" * 201
    is_valid, error = validate_title(long_title)
    assert is_valid == False
    assert "200" in error
    print("✓ validate_title rejects title > 200 chars")
    
    # Test validate_title - exactly 200 chars (should pass)
    title_200 = "x" * 200
    is_valid, error = validate_title(title_200)
    assert is_valid == True
    print("✓ validate_title accepts exactly 200 chars")
    
    # Test validate_description - valid
    is_valid, error = validate_description("Valid description")
    assert is_valid == True
    print("✓ validate_description accepts valid input")
    
    # Test validate_description - empty (should be valid)
    is_valid, error = validate_description("")
    assert is_valid == True
    print("✓ validate_description accepts empty string")
    
    # Test validate_description - too long
    long_desc = "x" * 1001
    is_valid, error = validate_description(long_desc)
    assert is_valid == False
    assert "1000" in error
    print("✓ validate_description rejects description > 1000 chars")
    
    # Test validate_description - exactly 1000 chars (should pass)
    desc_1000 = "x" * 1000
    is_valid, error = validate_description(desc_1000)
    assert is_valid == True
    print("✓ validate_description accepts exactly 1000 chars")
    
    # Test validate_id - valid
    is_valid, task_id, error = validate_id("42")
    assert is_valid == True
    assert task_id == 42
    print("✓ validate_id accepts valid number")
    
    # Test validate_id - invalid (not a number)
    is_valid, task_id, error = validate_id("abc")
    assert is_valid == False
    assert "valid number" in error.lower()
    print("✓ validate_id rejects non-numeric input")
    
    # Test validate_id - negative number
    is_valid, task_id, error = validate_id("-5")
    assert is_valid == False
    assert "positive" in error.lower()
    print("✓ validate_id rejects negative numbers")
    
    # Test validate_id - zero
    is_valid, task_id, error = validate_id("0")
    assert is_valid == False
    print("✓ validate_id rejects zero")
    
    print("\n✅ All validator tests passed!\n")


def test_edge_cases():
    """Test edge cases and boundary conditions."""
    print("Testing edge cases...")
    
    tm = TaskManager()
    
    # Test with special characters in title
    task = tm.add_task("Task with émojis 🎉", "Description with special chars: @#$%")
    assert task["title"] == "Task with émojis 🎉"
    print("✓ Handles special characters and emojis")
    
    # Test with leading/trailing whitespace
    task = tm.add_task("  Title with spaces  ", "  Description with spaces  ")
    assert task["title"] == "Title with spaces"
    assert task["description"] == "Description with spaces"
    print("✓ Trims leading/trailing whitespace")
    
    # Test multiple tasks to verify ID increment
    for i in range(5):
        task = tm.add_task(f"Task {i}")
    tasks = tm.get_all_tasks()
    assert len(tasks) == 7  # 2 from before + 5 new
    assert tasks[-1]["id"] == 7
    print("✓ ID auto-increment works correctly")
    
    # Test updating non-existent task
    success = tm.update_task(9999, title="Non-existent")
    assert success == False
    print("✓ update_task handles non-existent ID")
    
    # Test toggling non-existent task
    success = tm.toggle_complete(9999)
    assert success == False
    print("✓ toggle_complete handles non-existent ID")
    
    print("\n✅ All edge case tests passed!\n")


def main():
    """Run all tests."""
    print("=" * 60)
    print("Todo Console App - Test Suite")
    print("=" * 60)
    print()
    
    try:
        test_task_manager()
        test_validators()
        test_edge_cases()
        
        print("=" * 60)
        print("🎉 ALL TESTS PASSED!")
        print("=" * 60)
        return 0
    
    except AssertionError as e:
        print(f"\n❌ Test failed: {e}")
        return 1
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}")
        import traceback
        traceback.print_exc()
        return 1


if __name__ == "__main__":
    sys.exit(main())
