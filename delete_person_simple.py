import os
import csv
from datetime import datetime

print("=" * 50)
print("🗑️  SIMPLE ATTENDANCE DELETION")
print("=" * 50)

# Get the person's name
person_name = input("Enter the exact name to delete: ").strip()

if not person_name:
    print("❌ No name entered. Exiting...")
    exit()

print(f"\n🔍 Searching for '{person_name}' in attendance records...")

# Go through all CSV files in attendance folder
attendance_folder = "attendance"
deleted_count = 0
files_modified = []

if not os.path.exists(attendance_folder):
    print("❌ Attendance folder not found!")
    exit()

# Loop through each CSV file
for filename in os.listdir(attendance_folder):
    if filename.endswith('.csv'):
        filepath = os.path.join(attendance_folder, filename)
        
        # Read all records
        with open(filepath, 'r', encoding='utf-8') as f:
            reader = csv.reader(f)
            all_records = list(reader)
        
        # Separate records to keep vs delete
        records_to_keep = []
        records_deleted = []
        
        for record in all_records:
            if len(record) >= 2:
                if record[0].lower() == person_name.lower():
                    records_deleted.append(record)
                else:
                    records_to_keep.append(record)
        
        # If we deleted something, save the file
        if len(records_deleted) > 0:
            with open(filepath, 'w', newline='', encoding='utf-8') as f:
                writer = csv.writer(f)
                writer.writerows(records_to_keep)
            
            deleted_count += len(records_deleted)
            files_modified.append(f"{filename} ({len(records_deleted)} records)")
            
            # Show what was deleted
            print(f"\n📁 In {filename}:")
            for rec in records_deleted:
                print(f"   ❌ {rec[1]} - {rec[0]}")

# Final summary
print("\n" + "=" * 50)
if deleted_count > 0:
    print(f"✅ SUCCESS! Deleted {deleted_count} record(s) for '{person_name}'")
    print("📁 Modified files:")
    for f in files_modified:
        print(f"   • {f}")
else:
    print(f"❌ No records found for '{person_name}'")
print("=" * 50)

input("\nPress Enter to exit...")