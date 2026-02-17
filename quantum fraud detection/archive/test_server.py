#!/usr/bin/env python3

print("Testing imports...")

try:
    from user_generation_system_simple import SimpleUserGenerationSystem
    print("✅ Successfully imported SimpleUserGenerationSystem")
    
    # Test creating an instance
    system = SimpleUserGenerationSystem()
    print("✅ Successfully created SimpleUserGenerationSystem instance")
    
    # Test reset
    system.reset()
    print("✅ Successfully reset system")
    
    # Test creating users
    users = system.create_20_users_with_random_fraudsters()
    print(f"✅ Successfully created {len(users)} users")
    
except Exception as e:
    print(f"❌ Error: {e}")
    import traceback
    traceback.print_exc()
