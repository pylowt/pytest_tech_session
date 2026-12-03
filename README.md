# Exercise: replace repeated setup with pytest fixtures

**Time:** 20-25 minutes. **Audience:** Python developers familiar with `unittest`.

The shopping cart in `cart.py` already works. Prices are integer pence, so
`350` means GBP 3.50. Your task is to refactor the tests, not the application.
No database, network, or extra plugins are needed.

## Get started

Use your existing Python environment, or create and activate a virtual environment:

```bash
python -m venv .venv
source .venv/bin/activate
```

Install pytest and run the starter tests from this directory:

```bash
python -m pip install -r requirements.txt
python -m pytest tests -v
```

Open `tests/test_cart.py`. All four cart tests should pass before you start.
Each repeats the same setup, much like code you might put in `unittest.setUp()`.
There is also a passing receipt test in `tests/test_receipt.py` for part 3.
Fixtures in these exercises do not request other fixtures. Tests request
custom and built-in fixtures directly.

## 1. Create your first fixture

Import `pytest` and create a fixture named `cart` in `tests/test_cart.py`.
It should construct and return a new `ShoppingCart` with the existing prices.
Define the price dictionary inside the fixture, not in another fixture.

The general pattern is:

```python
@pytest.fixture
def some_dependency():
    return ...


def test_something(some_dependency):
    ...
```

Update the first three tests to request `cart` as a function parameter, and
remove their local price dictionaries and cart construction. Keep the final
test's setup local: it specifically checks that the cart uses the dictionary
supplied by its caller. Run the tests again.

**Discuss:** Who calls the fixture? How does pytest know which fixture to use?
Pytest matches the test parameter to the fixture name; you do not call the
fixture directly.

## 2. Explore isolation and scope

By default, fixtures have function scope. Each test receives a fresh cart and
a fresh price dictionary, so one test's changes do not leak into another.

Temporarily change the cart fixture to `@pytest.fixture(scope="module")`.
Run the tests and inspect the failures: the cart now retains items between
tests. Sharing mutable setup changes the meaning of your tests.

Restore the default function scope and run the tests again.

**Discuss:** Why not simply use module scope to make all setup faster?
Shared state can make results depend on which tests ran before them.
## 3. Use yield for setup and teardown

Open `tests/test_receipt.py`. It writes a shopping-cart total to a receipt file.
The test currently opens the file and closes it with `try/finally`. Refactor
that resource management into a fixture named `receipt` in the same module.

The fixture should:

1. Import the standard-library `tempfile` module.
2. Open a file using `tempfile.TemporaryFile(mode="w+", encoding="utf-8")`.
3. Print `SETUP: receipt opened`, then **yield** the open file.
4. Close the file in a `finally` block and print whether it is closed.

Here is the lifecycle pattern (replace the placeholder operations):

```python
@pytest.fixture
def resource():
    handle = acquire_resource()
    try:
        yield handle
    finally:
        release_resource(handle)
```

The fixture takes no arguments and does not request another fixture.
Update the test to request `receipt` instead of `tmp_path`. Remove its file
opening and `try/finally`, but retain the cart setup, writing, seeking, and
assertions. The fixture owns the file's lifetime; the test uses it.

Run with output capture disabled to observe setup and teardown:

```bash
python -m pytest tests/test_receipt.py -v -s --setup-show
```

Now temporarily change the expected total to an incorrect value and rerun.
Even though the assertion fails, the teardown message should confirm the
file is closed. Restore the correct expectation afterward.

**What happened?** Pytest runs the fixture up to `yield`, passes the yielded
file to the test, then resumes the fixture during teardown. Unlike `return`,
`yield` lets setup and cleanup live together. The `finally` block makes
cleanup explicit; a `with open(...)` block around `yield` is also idiomatic.

**Important boundary:** If fixture setup fails before reaching `yield`,
pytest does not resume its post-yield code. Ordinary Python `try/finally`
still applies to operations inside the `try` block. Acquire resources carefully
so that later setup failures cannot leak an already-acquired resource.

Closing this temporary file also removes its underlying storage.
Do not rely on a later test to verify teardown: tests should run independently.
Using `tmp_path` directly in tests is covered in exercise 4.

## Finished when

- All four original tests still pass, with their behaviour assertions intact.
- The first three tests share a simple cart fixture with no arguments.
- The final test keeps its own setup to verify the supplied price dictionary.
- You can explain why function scope prevents state leaking between tests.
- The receipt test uses a yield fixture, with no manual file cleanup in the test.
- You have observed the file closing even after a deliberate assertion failure.

Inspect the setup and teardown with:

```bash
python -m pytest tests -v --setup-show
```

## Optional extension: share fixtures across test files

Move your cart fixture into `tests/conftest.py`, including the imports it
needs. Remove its definition from `test_cart.py`. Do not import the fixture
into the test module: pytest discovers them automatically.

Create a second test module, request `cart`, and check that adding an unknown
product raises `KeyError` using `pytest.raises`.

## Worked solution

Try the exercise before opening `solutions/test_cart_solution.py` and
`solutions/test_receipt_solution.py`.

```bash
python -m pytest solutions -v
```

The solution covers the core exercise; the optional extension is left for you.
Running `python -m pytest` without a path runs both the starter and solution.
It also runs the demonstration tests in `examples/`.

## Exercise 2: replace repeated tests with parametrization

**Time:** 10-15 minutes.

Open `tests/test_cart_parameters.py`. This is a standalone exercise: you do
not need to finish the fixture exercise first. The three tests check the same
behaviour with different products and expected totals.

Run the starting point:

```bash
python -m pytest tests/test_cart_parameters.py -v
```

### 1. Combine the cases into one test

Replace the three tests with a single test called `test_cart_total`.
Import `pytest` and decorate the test with `@pytest.mark.parametrize`.
Use two parameters: `products` (a list of product names) and `expected_total`.

Preserve these cases:

| Products | Expected total (pence) |
|----------|------------------------|
| `["coffee"]` | 350 |
| `["tea"]` | 200 |
| `["coffee", "tea"]` | 550 |

For reference, the decorator's structure is:

```python
@pytest.mark.parametrize(
    "input_value, expected",
    [
        ("first input", "first result"),
        ("second input", "second result"),
    ],
)
def test_something(input_value, expected):
    ...
```

Inside your test, create a fresh cart with the existing prices, loop over
`products` to add each item, then assert the total once. The loop performs
the actions for **one** case; the decorator supplies the separate cases.
Do not loop over the entire case table inside the test.

### 2. Add edge cases and readable IDs

Add two more rows without changing the test body:

- An empty list of products should total `0`.
- Two coffees should total `700`.

Give all five cases descriptive IDs: `coffee`, `tea`, `mixed`, `empty`, and
`repeated-product`. Use `pytest.param(..., id="...")` for each row, or an
`ids=[...]` argument to the decorator.

Run with `-v` and check that pytest reports five separate results. Then run
just the empty-cart case:

```bash
python -m pytest tests/test_cart_parameters.py -v -k empty
```

### 3. See how failures are isolated

Temporarily change one expected total to an incorrect value. Run the whole
file again: you should see **one failed case and four passing cases**.
Restore the correct total afterward.

**Discuss:** How does this differ from a loop containing several assertions?
How does it compare with `unittest.subTest()`?

### Optional: combine fixtures and parameters

Extract cart creation into a function-scoped `cart` fixture. Request it
alongside `products` and `expected_total` in the test signature.
Each parametrized case gets a fresh cart; items must not accumulate between
cases.

**Finished when:** One test function produces five independently reported
cases with meaningful IDs, and all five pass.

The worked solution, including the optional fixture, is in
`solutions/test_cart_parameters_solution.py`:

```bash
python -m pytest solutions/test_cart_parameters_solution.py -v
```

## Exercise 3: migrate a unittest TestCase

**Time:** 10-15 minutes. **File:** `tests/test_unittest_cart.py`.

All starter tests pass: unittest is supported by pytest. The exercise is to
express the same behaviour in pytest style, not fix the application.
On pytest versions before 9, individual unittest subtests do not have native
reporting support.

1. Replace the `TestCase` class with plain test functions.
2. Replace `setUp()` with one function-scoped `cart` fixture. Define the
   prices inside it and return a new cart; the fixture takes no arguments.
3. Replace `self.assert*` calls with ordinary assertions.
4. Replace `assertRaises` with `pytest.raises`. Preserve the check on the
   exception's arguments and the check that the cart remains empty.
5. Replace the `subTest` loop with parametrization. Keep all five cases and
   give them readable IDs.

Do not simply remove the base class: pytest will not call `setUp()` on a
plain class, nor inject fixture arguments into unittest test methods.

```bash
python -m pytest tests/test_unittest_cart.py -v
```

**Finished when:** Eight independent test items pass (three standalone tests
and five parametrized cases), no unittest imports remain, and all original
behaviour assertions are preserved.

**Solution:** `solutions/test_unittest_cart_solution.py`.

## Exercise 4: replace manual isolation with built-in fixtures

**Time:** 10-15 minutes. **File:** `tests/test_unittest_output.py`.

The application functions in `workshop.py` already work for these tests.
Convert the TestCase to plain pytest tests without changing application code:

| Existing approach | Replace with |
|---|---|
| `TemporaryDirectory`, `setUp`, `addCleanup` | `tmp_path` |
| `patch.dict` to set currency | `monkeypatch.setenv` |
| Clearing the environment for the default | `monkeypatch.delenv` for `CURRENCY` only |
| `self.assertLogs` | `caplog` at INFO level |
| `StringIO` and `redirect_stdout` | `capsys` |
| `self.assert*` | Ordinary assertions |

Preserve the checks for file existence, its parent directory, exact file
content, log level/message/logger, and printed output. Do not rely on the
developer's environment, a fixed output directory, or test execution order.

```bash
python -m pytest tests/test_unittest_output.py -v
```

**Finished when:** All four tests pass and the test module no longer imports
unittest, tempfile, io, pathlib or contextlib.

**Solution:** `solutions/test_unittest_output_solution.py`.

## Exercise 5: custom markers and expected failures

**Time:** 5-10 minutes. **File:** `tests/test_markers.py`.

1. Mark the basic slug test as `smoke`.
2. Mark the batch test as `slow`. This tiny example stands in for expensive
   processing; do not add a sleep just to make it slow.
3. Inspect the marker registrations in `pytest.ini`.
4. Replace the punctuation test's `skip` with `xfail`. Give a reason, set
   `strict=True`, and restrict the expected failure to `AssertionError`.
   Do not change `title_to_slug`: its missing punctuation handling is the
   known defect this exercise documents.

```bash
python -m pytest tests/test_markers.py --strict-markers -v
python -m pytest tests/test_markers.py -m smoke -v
python -m pytest tests/test_markers.py -m slow -v
python -m pytest tests/test_markers.py -m "not slow" -v
```

**Finished when:** The whole file reports two passes and one expected failure.
Each positive marker selector runs one test. Explain why the unmarked xfail
test still runs under `-m "not slow"`, and why xfail executes a test whereas
skip does not.

**Stretch:** Temporarily change the punctuation test to expect `"hello-world!"`.
With strict xfail this unexpected pass fails the run. Restore the original
expectation afterward.

**Solution:** `solutions/test_markers_solution.py`.

## Suggested workshop routes

- **25-30 minutes:** Exercises 3 and 4, then discuss markers.
- **About an hour:** Exercises 1-5, with the fixture scope and teardown
  experiments as group demonstrations.

Run starter tests and worked solutions separately:

```bash
python -m pytest tests --strict-markers -v
python -m pytest solutions --strict-markers -v
```

Starters deliberately contain duplication, unittest idioms and one skipped
test, but no unexpected failures. Refactoring should preserve the assertions,
not delete them to make the suite green. Solutions contain one expected
failure documenting the intentionally unsupported punctuation behaviour.
