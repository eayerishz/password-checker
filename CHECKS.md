## Section 1. What it must do.
### `checker.py`

| Input | Expected | Got |
|---|---|---|
| `Sun7!` | `rating: weak`, `reason: too short` | `rating: weak`, `reason: too short` |
| `Sunset7!` | `rating: medium` | `rating: medium` |
| `sunset7!` | `rating: medium`, `reason: missing uppercase` | `rating: medium`, `reason: missing uppercase` |
| `Sunset-Road-7` | `rating: strong` | `rating: strong` |
| `purple lamp river` | `rating: strong`, `reason: missing uppercase`, `reason: missing digit` | `rating: strong`, `reason: missing uppercase`, `reason: missing digit` |


## Section 2. Awkward Inputs.
### `checker.py`

| Input | Expected | Got |
|---|---|---|
| (just press Enter) | `rating: weak`, `reason: too short`, `reason: missing uppercase`, `reason: missing lowercase`, `reason: missing digit`, `reason: missing symbol` | `rating: weak`, `reason: too short`, `reason: missing uppercase`, `reason: missing lowercase`, `reason: missing digit`, `reason: missing symbol` |
| one space | `rating: weak`, `reason: too short`, `reason: missing uppercase`, `reason: missing lowercase`, `reason: missing digit` | `rating: weak`, `reason: too short`, `reason: missing uppercase`, `reason: missing lowercase`, `reason: missing digit` |
| eight spaces | `rating: medium`, `reason: missing uppercase`, `reason: missing lowercase`, `reason: missing digit` | `rating: medium`, `reason: missing uppercase`, `reason: missing lowercase`, `reason: missing digit` |
| ` Sunset7` (one space in front) | `rating: medium` | `rating: medium` |
| `Sunse7!` (7 characters) | `rating: weak`, `reason: too short` | `rating: weak`, `reason: too short` |
| `Sunsetroad7` (11 characters, three types) | `rating: medium`, `reason: missing symbol` | `rating: medium`, `reason: missing symbol` |
| `sunsetroad7!` (12 characters, three types) | `rating: strong`, `reason: missing uppercase` | `rating: strong`, `reason: missing uppercase` |
| `sunsetroad77` (12 characters, two types) | `rating: medium`, `reason: missing uppercase`, `reason: missing symbol`| `rating: medium`, `reason: missing uppercase`, `reason: missing symbol` |
| `sunsetroadway` (13 characters, one type) | `rating: medium`, `reason: missing uppercase`, `reason: missing digit`, `reason: missing symbol` | `rating: medium`, `reason: missing uppercase`, `reason: missing digit`, `reason: missing symbol` |
| `sunsetroadways` (14 characters, one type) | `rating: strong`, `reason: missing uppercase`, `reason: missing digit`, `reason: missing symbol` | `rating: strong`, `reason: missing uppercase`, `reason: missing digit`, `reason: missing symbol` |


## Step 2.
### `checker.py`

| Input | Expected | Got |
|---|---|---|
| `SUNSET7!` | `rating: medium`, `reason: missing lowercase` | `rating: medium`, `reason: missing lowercase` |
| `Sunsets!` | `rating: medium`, `reason: missing digit` | `rating: medium`, `reason: missing digit` |
| `Sunset77` | `rating: medium`, `reason: missing symbol` | `rating: medium`, `reason: missing symbol` |


## Step 7.
### `checker.py`

| Input | Expected | Got |
|---|---|---|
| `Sunsetroadways7!` (16 characters, four types) | `rating: strong` | `rating: strong` |
| `Sunsetroad7!` (12 characters, four types) | `rating: strong` | `rating: strong` |


## Section 4. Find the insecure thing
### `account.py`

| Program | Input | Expected | Got |
|---|---|---|---|
| account.py | `sunset7` | `Account created.` | `Rejected: sunset7 has no digit.` |
| account.py | `(just press Enter)` | `Rejected: password has no digit.` | `Account created.` |