"""
Data Format Converter

This script converts telemetry data between different timestamp formats.
- data-1.json: Contains ISO 8601 formatted timestamps 
- data-2.json: Contains millisecond timestamps (target format)
- data-result.json: Shows the expected unified output format

The goal is to convert all data to use millisecond timestamps consistently.
"""

import json
from datetime import datetime
import dateutil.parser


def load_json_data(filename):
    """Load JSON data from file."""
    with open(filename, 'r') as f:
        return json.load(f)


def save_json_data(data, filename):
    """Save JSON data to file."""
    with open(filename, 'w') as f:
        json.dump(data, f, indent=2)


def iso_to_milliseconds(iso_timestamp):
    """
    IMPLEMENT: Convert ISO 8601 timestamp to milliseconds since epoch.
    
    Args:
        iso_timestamp (str): ISO 8601 formatted timestamp (e.g., "2023-09-06T10:30:45.123Z")
    
    Returns:
        int: Milliseconds since Unix epoch
        
    Hint: Use the approach from the Stack Overflow link to handle cross-platform issues.
    The '%s' format specifier doesn't work on Windows, so use datetime.timestamp() instead.
    """
    # Parse the ISO 8601 timestamp using dateutil parser
    # This handles various ISO formats and timezone info automatically
    parsed_time = dateutil.parser.parse(iso_timestamp)
    
    # Ensure we're working with UTC timezone for consistent results
    # The Z suffix indicates UTC, so we need to make sure it's treated as such
    if parsed_time.tzinfo is None:
        # If no timezone info, assume UTC
        from datetime import timezone
        parsed_time = parsed_time.replace(tzinfo=timezone.utc)
    
    # Convert to milliseconds since epoch using timestamp() method
    # This avoids the Windows compatibility issue with %s format specifier
    timestamp_ms = int(parsed_time.timestamp() * 1000)
    
    return timestamp_ms


def convert_data_format(data):
    """
    IMPLEMENT: Convert data structure to use millisecond timestamps.
    
    Args:
        data (dict): Data structure with potentially mixed timestamp formats
        
    Returns:
        dict: Data structure with all timestamps converted to milliseconds
        
    This function should:
    1. Deep copy the data structure
    2. Find all timestamp fields 
    3. Convert ISO 8601 timestamps to milliseconds
    4. Leave millisecond timestamps unchanged
    """
    import copy
    
    # Create a deep copy to avoid modifying the original data
    converted_data = copy.deepcopy(data)
    
    def convert_timestamps_recursive(obj):
        """Recursively find and convert timestamp fields."""
        if isinstance(obj, dict):
            for key, value in obj.items():
                if key == 'timestamp':
                    # Handle timestamp field
                    if isinstance(value, str):
                        # Convert ISO 8601 string to milliseconds
                        obj[key] = iso_to_milliseconds(value)
                    elif isinstance(value, (int, float)):
                        # Already in numeric format (milliseconds), keep as-is
                        obj[key] = int(value)
                else:
                    # Recursively process nested structures
                    convert_timestamps_recursive(value)
        elif isinstance(obj, list):
            # Process each item in the list
            for item in obj:
                convert_timestamps_recursive(item)
    
    # Apply the conversion recursively
    convert_timestamps_recursive(converted_data)
    
    return converted_data


def main():
    """Main function to test the conversion."""
    print("=== Data Format Converter ===")
    
    # Load the different data formats
    print("Loading data files...")
    data1 = load_json_data('data-1.json')  # ISO timestamps
    data2 = load_json_data('data-2.json')  # Millisecond timestamps  
    expected_result = load_json_data('data-result.json')  # Expected output
    
    print("Original data-1.json (ISO timestamps):")
    print(json.dumps(data1, indent=2))
    print("\nOriginal data-2.json (millisecond timestamps):")
    print(json.dumps(data2, indent=2))
    
    # Test the conversion functions
    print("\n=== Testing Conversion Functions ===")
    
    # Test ISO to milliseconds conversion
    test_iso = "2023-09-06T10:30:45.123Z"
    expected_ms = 1693996245123
    
    try:
        converted_ms = iso_to_milliseconds(test_iso)
        print(f"ISO conversion test:")
        print(f"  Input: {test_iso}")
        print(f"  Output: {converted_ms}")
        print(f"  Expected: {expected_ms}")
        print(f"  ✓ PASS" if converted_ms == expected_ms else f"  ✗ FAIL")
    except Exception as e:
        print(f"  ✗ FAIL - Exception: {e}")
    
    # Test data format conversion
    try:
        converted_data1 = convert_data_format(data1)
        converted_data2 = convert_data_format(data2)
        
        print(f"\nData conversion test:")
        print(f"  Data1 converted successfully: {'✓' if converted_data1 else '✗'}")
        print(f"  Data2 converted successfully: {'✓' if converted_data2 else '✗'}")
        
        # Check if converted data matches expected format
        if converted_data1 and converted_data2:
            data1_matches = converted_data1 == expected_result
            data2_matches = converted_data2 == expected_result
            
            print(f"  Data1 matches expected: {'✓' if data1_matches else '✗'}")
            print(f"  Data2 matches expected: {'✓' if data2_matches else '✗'}")
            
            if data1_matches and data2_matches:
                print("\n🎉 ALL TESTS PASSED!")
                print("Both data formats successfully converted to unified format.")
            else:
                print("\n❌ TESTS FAILED!")
                print("Converted data doesn't match expected format.")
                if not data1_matches:
                    print("Data1 conversion issues:")
                    print("Expected:", json.dumps(expected_result, indent=2))
                    print("Got:", json.dumps(converted_data1, indent=2))
        
    except Exception as e:
        print(f"  ✗ FAIL - Exception in data conversion: {e}")
    
    print("\n=== Conversion Complete ===")


if __name__ == "__main__":
    main()