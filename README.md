# Exercise: replace repeated setup with pytest fixtures

**Time:** 25-30 minutes. **Audience:** Python developers familiar with `unittest`.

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
There is also a passing receipt test in `tests/test_receipt.py` for part 5.

## 1. Create your first fixture

Import `pytest` and create a fixture named `prices` in `tests/test_cart.py`.
It should return the existing dictionary of product prices.

The general pattern is:

```python
@pytest.fixture
def some_dependency():
    return ...


def test_something(some_dependency):
    ...
```

Update all four tests to request `prices` as a function parameter, and remove
their local price dictionaries. Keep constructing the cart inside each test
for now. Run the tests again.

**Discuss:** Who calls the fixture? How does pytest know which fixture to use?
Pytest matches the test parameter to the fixture name; you do not call the
fixture directly.

## 2. Make one fixture depend on another

Create a `cart` fixture that requests `prices` and returns a new `ShoppingCart`.
Update the tests to request `cart` and remove their repeated cart construction.
Only the final test needs to request `prices` directly as well.

Your dependencies now look like this:

```text
prices -> cart -> test
```

Run the tests again. Keep the existing behaviour assertions.

**Discuss:** How is this different from putting everything in `setUp()`?
A test can request just the dependencies it needs, and fixtures can reuse
other fixtures without duplicating setup.

## 3. Prove that fixture values are shared within a test

In `test_cart_uses_the_supplied_prices`, request both `cart` and `prices`.
Add this assertion before changing the coffee price:

```python
assert cart.prices is prices
```

Why does this pass even though both the test and the cart fixture request
`prices`? Pytest caches the fixture result within the test: both receive the
same dictionary, not two separately created dictionaries.

## 4. Explore isolation and scope

By default, fixtures have function scope. Each test receives a fresh cart and
a fresh price dictionary, so one test's changes do not leak into another.

Temporarily change **both** fixtures to `@pytest.fixture(scope="module")`.
Run the tests and inspect the failures: the cart now retains items between
tests. Sharing mutable setup changes the meaning of your tests.

Restore the default function scope and run the tests again.

**Discuss:** Why not simply use module scope to make all setup faster?
Shared state can make results depend on which tests ran before them.
Also, a module-scoped cart cannot depend on function-scoped prices: the
dependency must live at least as long as the fixture requesting it.

## 5. Use yield for setup and teardown

Open `tests/test_receipt.py`. It writes a shopping-cart total to a receipt file.
The test currently opens the file and closes it with `try/finally`. Refactor
that resource management into a fixture named `receipt` in the same module.

The fixture should:

1. Request pytest's built-in `tmp_path` fixture, which provides a unique
   temporary directory for each test.
2. Open `receipt.txt` in `"w+"` mode with UTF-8 encoding.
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

Here, cleanup means **closing the file handle**, not deleting the directory.
Pytest manages `tmp_path` separately and may retain temporary files for
inspection. Do not rely on a later test to verify teardown: tests should run
independently.

## Finished when

- All four original tests still pass, with their behaviour assertions intact.
- Product prices are defined in one fixture.
- Cart construction happens in one fixture that depends on `prices`.
- The identity assertion proves fixture reuse within one test.
- You can explain why function scope prevents state leaking between tests.
- The receipt test uses a yield fixture, with no manual file cleanup in the test.
- You have observed the file closing even after a deliberate assertion failure.

Inspect the setup and teardown with:

```bash
python -m pytest tests -v --setup-show
```

## Optional extension: share fixtures across test files

Move your two fixtures into `tests/conftest.py`, including the imports they
need. Remove their definitions from `test_cart.py`. Do not import the fixtures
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
