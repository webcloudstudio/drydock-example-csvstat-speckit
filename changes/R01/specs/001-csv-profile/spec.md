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

### User Story 2 - Report the range on request (Priority: P2)

A user asks for the spread of the column, the maximum minus the minimum, without changing the default report.

**Acceptance Scenarios**:

1. **Given** a CSV file with header `value` and rows `-5`, `-2`, and `-9`, **When** the user runs `python csvstat.py --range FILE`, **Then** standard output is exactly the following two lines with a final newline, standard error is empty, and the exit code is 0, as FR-006 requires:

   ```text
   column,type,rows,nulls,distinct,min,max,sum,mean,median,range
   value,integer,3,0,3,-9,-2,-16,-5.33,-5.00,7
   ```

2. **Given** a CSV file with header `value` and the single row `5`, **When** the user runs `python csvstat.py FILE --range`, **Then** the report ends with the field `0` under the header field `range` and the exit code is 0, as FR-006 requires.
3. **Given** the same file, **When** the user runs `python csvstat.py FILE` without `--range`, **Then** the output is byte-identical to the User Story 1 report, with no `range` field, as FR-006 requires.
4. **Given** no file argument, **When** the user runs `python csvstat.py --range`, **Then** the exit code is 2, standard output is empty, and standard error is not empty, as FR-007 requires.

## Requirements

- **FR-001**: The CLI accepts exactly one positional argument, the path of a UTF-8 CSV file.
- **FR-002**: The file has exactly one column named `value`, followed by one or more integer records. Integers match `-?[0-9]+`.
- **FR-003**: On valid input the CLI writes the header `column,type,rows,nulls,distinct,min,max,sum,mean,median` followed by one CSV row. Fields are `value`, `integer`, row count, `0`, count of distinct integer values, minimum, maximum, sum, mean, and median.
- **FR-004**: Mean and median use exactly two decimal places, rounded half away from zero. The other numerical fields are base-10 integers. Output uses LF line endings and ends in LF.
- **FR-005**: A missing or extra argument exits 2 with empty standard output. An unreadable file exits 1 with empty standard output. Invalid CSV, an incorrect header, no data records, extra fields, or a non-integer value exits 3 with empty standard output. Diagnostics go to standard error.
- **FR-006**: The optional flag `--range` may appear before or after the file argument. With it, the CLI appends `,range` to the header and `,<maximum minus minimum>` to the row as a base-10 integer. Without it, output is byte-identical to FR-003 and FR-004.
- **FR-007**: `--range` does not change error behavior: FR-005 exit codes and empty standard output apply unchanged, and `--range` without a file argument exits 2.
