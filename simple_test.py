"""
Simple test script to verify database operations
This script tests basic functionality without interactive authentication
"""

from database.db_operations import DatabaseContextManager
from datetime import datetime

def test_basic_operations():
    """Test basic database operations"""
    print("🧪 Testing Basic Database Operations")
    print("=" * 50)
    
    try:
        # Test connection and basic query
        print("1. Testing database connection...")
        
        with DatabaseContextManager() as (events_mgr, attendees_mgr, registration_mgr):
            # Test getting existing data
            print("✅ Connection successful!")
            
            # Get current events
            events = events_mgr.get_all_events()
            print(f"📅 Found {len(events)} existing events")
            
            # Get current attendees  
            attendees = attendees_mgr.get_all_attendees()
            print(f"👥 Found {len(attendees)} existing attendees")
            
            # Show some existing data
            if events:
                print("\nExisting Events:")
                for event in events[:3]:  # Show first 3
                    print(f"  - {event['EventName']} on {event['EventDate']}")
            
            if attendees:
                print("\nExisting Attendees:")
                for attendee in attendees[:3]:  # Show first 3
                    print(f"  - {attendee['FirstName']} {attendee['LastName']} ({attendee['Email']})")
            
            # Test adding new data
            print("\n2. Testing add operations...")
            
            # Try to add a new attendee
            new_attendee_success = attendees_mgr.add_attendee(
                first_name="Test",
                last_name="User", 
                email=f"test.user.{datetime.now().timestamp()}@example.com",
                phone_number="+1-555-TEST"
            )
            
            if new_attendee_success:
                print("✅ Successfully added new test attendee")
            else:
                print("❌ Failed to add test attendee")
            
            # Try to add a new event
            new_event_success = events_mgr.add_event(
                event_name=f"Test Event {datetime.now().timestamp()}",
                event_description="This is a test event created by the demo script",
                event_date=datetime(2025, 12, 31, 23, 59),
                location="Test Location",
                max_attendees=10
            )
            
            if new_event_success:
                print("✅ Successfully added new test event")
            else:
                print("❌ Failed to add test event")
            
            # Get updated counts
            events_after = events_mgr.get_all_events()
            attendees_after = attendees_mgr.get_all_attendees()
            
            print(f"\nAfter additions:")
            print(f"📅 Events: {len(events)} → {len(events_after)}")  
            print(f"👥 Attendees: {len(attendees)} → {len(attendees_after)}")
            
            # Test registrations
            registrations = registration_mgr.get_all_registrations()
            print(f"📝 Current registrations: {len(registrations)}")
            
            print("\n✅ All basic tests completed successfully!")
            
    except Exception as e:
        print(f"❌ Test failed with error: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    test_basic_operations()
