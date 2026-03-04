"""
Script 4: View attendance records
"""

import os
import pandas as pd
from datetime import datetime
from utils.attendance_utils import AttendanceUtils
import config

def view_attendance():
    """View attendance records"""
    
    attendance_utils = AttendanceUtils()
    
    while True:
        print("\n" + "="*50)
        print("📊 ATTENDANCE VIEWER")
        print("="*50)
        print("1. View today's attendance")
        print("2. View attendance by date")
        print("3. List all attendance files")
        print("4. View summary statistics")
        print("5. Export to Excel")
        print("6. Exit")
        print("="*50)
        
        choice = input("Enter your choice (1-6): ").strip()
        
        if choice == '1':
            # View today's attendance
            records = attendance_utils.get_today_attendance()
            today = datetime.now().strftime("%Y-%m-%d")
            
            print(f"\n📅 Attendance for Today ({today}):")
            print("-"*40)
            if records:
                # Group by name and count
                df = pd.DataFrame(records)
                summary = df.groupby('name').size().reset_index(name='count')
                for _, row in summary.iterrows():
                    print(f"✅ {row['name']}: {row['count']} time(s)")
                
                print("\n⏰ Detailed Records:")
                for record in records:
                    print(f"   {record['time']} - {record['name']}")
            else:
                print("No attendance records for today")
        
        elif choice == '2':
            # View by date
            date_str = input("Enter date (YYYYMMDD): ").strip()
            records = attendance_utils.get_attendance_by_date(date_str)
            
            if records:
                print(f"\n📅 Attendance for {date_str}:")
                print("-"*40)
                for record in records:
                    print(f"   {record['time']} - {record['name']}")
            else:
                print(f"No attendance records found for {date_str}")
        
        elif choice == '3':
            # List all files
            files = attendance_utils.get_all_attendance_files()
            print("\n📁 Attendance Files:")
            print("-"*40)
            if files:
                for f in files:
                    size = os.path.getsize(os.path.join(config.ATTENDANCE_DIR, f))
                    print(f"   📄 {f} ({size} bytes)")
            else:
                print("No attendance files found")
        
        elif choice == '4':
            # Summary statistics
            files = attendance_utils.get_all_attendance_files()
            if files:
                all_records = []
                for f in files:
                    date = f.replace('attendance_', '').replace('.csv', '')
                    records = attendance_utils.get_attendance_by_date(date)
                    all_records.extend(records)
                
                df = pd.DataFrame(all_records)
                print("\n📊 Overall Statistics:")
                print("-"*40)
                print(f"Total records: {len(df)}")
                print(f"Unique persons: {df['name'].nunique()}")
                print(f"Date range: {df['time'].min()} to {df['time'].max()}")
                
                print("\n🏆 Top Attendees:")
                top = df['name'].value_counts().head(5)
                for name, count in top.items():
                    print(f"   {name}: {count} times")
            else:
                print("No attendance data available")
        
        elif choice == '5':
            # Export to Excel
            try:
                files = attendance_utils.get_all_attendance_files()
                if files:
                    with pd.ExcelWriter('attendance_report.xlsx') as writer:
                        for f in files:
                            date = f.replace('attendance_', '').replace('.csv', '')
                            records = attendance_utils.get_attendance_by_date(date)
                            if records:
                                df = pd.DataFrame(records)
                                sheet_name = f"Day_{date}"
                                df.to_excel(writer, sheet_name=sheet_name, index=False)
                    
                    print("✅ Attendance exported to 'attendance_report.xlsx'")
                else:
                    print("No attendance data to export")
            except Exception as e:
                print(f"❌ Error exporting: {e}")
        
        elif choice == '6':
            print("👋 Goodbye!")
            break
        
        else:
            print("❌ Invalid choice. Please try again.")
        
        input("\nPress Enter to continue...")

if __name__ == "__main__":
    view_attendance()