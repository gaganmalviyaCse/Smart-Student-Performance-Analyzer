import csv
from pathlib import Path
FILE = Path(__file__).with_name('students.csv')
SUBJECTS = ['Python', 'Mathematics', 'Physics']

def analyze(name, marks):
    if not name.strip() or len(marks) != 3 or any(not 0 <= m <= 100 for m in marks):
        raise ValueError('Enter a name and three marks from 0 to 100.')
    total = sum(marks)
    percentage = total / 3
    passed = min(marks) >= 40
    grade = ('A' if percentage >= 80 else 'B' if percentage >= 60 else 'C' if percentage >= 40 else 'D') if passed else 'F'
    return [name.strip(), *marks, total, round(percentage, 2), grade, 'Pass' if passed else 'Fail']

def ranking(rows):
    return sorted(rows, key=lambda r: r[4], reverse=True)

def main():
    rows = []
    while True:
        print('\n1. Add student  2. Ranking  3. Save CSV  4. Exit')
        choice = input('Choice: ')
        if choice == '1':
            try:
                name = input('Name: ')
                marks = [int(input(s + ' marks: ')) for s in SUBJECTS]
                row = analyze(name, marks)
                rows.append(row)
                print(f'{row[0]}: Total={row[4]}, Percentage={row[5]:.2f}%, Grade={row[6]}, {row[7]}')
            except ValueError as e:
                print('Invalid input:', e)
        elif choice == '2':
            if not rows:
                print('No records.')
            else:
                for i, r in enumerate(ranking(rows), 1):
                    print(f'{i}. {r[0]} - {r[5]:.2f}% ({r[7]})')
                print('Topper:', ranking(rows)[0][0])
        elif choice == '3':
            try:
                with FILE.open('w', newline='', encoding='utf-8') as f:
                    writer = csv.writer(f)
                    writer.writerow(['Name', *SUBJECTS, 'Total', 'Percentage', 'Grade', 'Status'])
                    writer.writerows(rows)
                print('Saved students.csv')
            except OSError as e:
                print('Save failed:', e)
        elif choice == '4':
            break
        else:
            print('Invalid choice.')

if __name__ == '__main__':
    main()
