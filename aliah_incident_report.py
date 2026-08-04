
reports = [] 

while True:
    print("=== STUDENT INCIDENT REPORT MANAGEMENT SYSTEM ===")
    print("1. Submit a new report")
    print("2. Review all submitted reports")
    print("3. Update report status")
    print("4. Count reports by status")
    print("5. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        print("=== SUBMIT NEW REPORT ===")
        reporter = input("Enter reporter name: ")
        incident = input("Enter incident type (lost id / room issue / lab equipment damage / bullying): ")
        priority = input("Enter priority (low/medium/high): ")
        description = input("Enter incident description: ")
        evidence = input("Evidence attached? (yes/no): ")
        report_id = len(reports) + 1
        status = "Submitted"

        report = [report_id, reporter, incident, priority, description, evidence, status]
        reports.append(report)
        print("Report submitted successfully! Assigned Report ID:", report_id)

    elif choice == 2:
        print("=== REVIEW ALL SUBMITTED REPORTS ===")
        if not reports:
            print("No reports yet.")
        else:
            for r in reports:
                print("ID:", r[0], ""
                "| Reporter:", r[1], ""
                "| Incident:", r[2], ""
                "| Priority:", r[3], "| Status:", r[6])

    elif choice == 3:
        print("=== UPDATE REPORT STATUS ===")
        rid = int(input("Enter Report ID: "))
        found = False
        for r in reports:
            if r[0] == rid:
                new_status = input("Enter new status: ")
                r[6] = new_status
                print("Status updated!")
                found = True
        if not found:
            print("Report not found.")

    elif choice == 4:
        print("=== COUNT REPORTS BY STATUS ===")
        status_count = {}
        for r in reports:
            status_count[r[6]] = status_count.get(r[6], 0) + 1
        for s, c in status_count.items():
            print(s, ":", c)

    elif choice == 5:
        print("Exiting...")
        break

    else:
        print("Invalid choice. Try again.")
