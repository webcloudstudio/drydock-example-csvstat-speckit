# Feature Specification: CSV Integer Profile

## User Scenarios & Testing

### User Story 1 - Profile an integer column (Priority: P1)

A user profiles a single-column CSV file of integers.

**Acceptance Scenarios**:

1. **Given** a CSV file with header `value` and rows `1`, `2`, and `3`, **When** the user runs `python csvstat.py FILE`, **Then** standard output is exactly the following two lines with a final newline, standard error is empty, and the exit code is 0, as FR-003 and FR-004 require:

   ```text
   column,type,rows,nulls,distinct,min,max,sum,mean,median
   value,integer,3,0,3,1,3,6,2.00,2.00
   ```

2. **Given** no argument, **When** the user runs `python csvstat.py`, **Then** the exit code is 2, standard output is empty, and standard error is not empty, as FR-001 and FR-005 require.
3. **Given** a CSV file with header `value` and rows `4` and `1.5`, **When** the user runs `python csvstat.py FILE`, **Then** the exit code is 3, standard output is empty, and standard error is not empty, as FR-002 and FR-005 require.

## Requirements

- **FR-001**: The CLI accepts exactly one positional argument, the path of a UTF-8 CSV file.
- **FR-002**: The file has exactly one column named `value`, followed by one or more integer records. Integers match `-?[0-9]+`.
- **FR-003**: On valid input the CLI writes the header `column,type,rows,nulls,distinct,min,max,sum,mean,median` followed by one CSV row. Fields are `value`, `integer`, row count, `0`, count of distinct integer values, minimum, maximum, sum, mean, and median.
- **FR-004**: Mean and median use exactly two decimal places, rounded half away from zero. The other numerical fields are base-10 integers. Output uses LF line endings and ends in LF.
- **FR-005**: A missing or extra argument exits 2 with empty standard output. An unreadable file exits 1 with empty standard output. Invalid CSV, an incorrect header, no data records, extra fields, or a non-integer value exits 3 with empty standard output. Diagnostics go to standard error.
