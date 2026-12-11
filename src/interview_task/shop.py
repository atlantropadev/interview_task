"""OOP task: a tiny shop, built in three levels.

Implement the classes below until ``pytest -m oop`` passes. Go level by level:

    pytest -m oop -k Basic
    pytest -m oop -k Intermediate
    pytest -m oop -k Advanced

The docstrings are the spec and ``tests/oop/test_shop.py`` shows the exact expectations.
Change anything you like (bases, decorators, helpers, new classes) as long as the tests pass.
All money is in integer cents.
"""

from __future__ import annotations


class Product:
    """Level 1 (basic): a product in the shop.

    - ``Product(name, price_cents, category="general")``
    - ``name`` must be a non-blank string (else ``ValueError``) and cannot be changed later.
    - ``price_cents`` must be an ``int`` (else ``TypeError``) above 0 (else ``ValueError``).
      It can be changed later, but the same rules apply.
    - Error messages name the field, e.g. ``ValueError("price_cents must be positive")``.
    - ``display_price`` is read-only and looks like ``"$29.99"``.
    - ``repr()`` looks like a constructor call with keyword arguments:
      ``Product(name='Sauce Labs Backpack', price_cents=2999, category='accessories')``
    - Products are identified by name: same name means equal (also in sets and as dict keys).
    - ``Product.from_listing("Sauce Labs Bike Light: $9.99")`` builds a product from a listing.
    """


class Cart:
    """Level 2 (intermediate): what the customer is about to buy.

    - ``cart.add(product, quantity=1)``; adding a product again increases its quantity.
      ``quantity`` must be a positive ``int`` (else ``ValueError``).
    - ``cart.remove(product)`` removes the product completely (``KeyError`` if missing).
    - ``len(cart)`` counts items (quantities summed), like the cart badge on the website.
    - ``product in cart`` works; iterating yields ``(product, quantity)`` pairs in the order
      products were first added.
    - ``cart.subtotal_cents`` is the sum of ``price_cents * quantity``.
    - ``cart.total_cents(discount=None)`` is the subtotal after an optional discount.
    """


class Discount:
    """Base type for all discounts.

    Level 2 (intermediate):

    - Discounts are abstract: ``Discount()`` raises ``TypeError``, and so does any subclass that
      does not implement ``apply(subtotal_cents) -> int`` (the new total, never below 0).

    Level 3 (advanced):

    - Discounts are immutable values: same type and value means equal (and equal hash);
      setting an attribute raises ``AttributeError``.
    - ``first + second`` is a discount applying ``first`` and then ``second``; ``sum()`` of
      discounts works too. Adding anything else to a discount raises ``TypeError``.
    - ``Discount.from_code("PCT15")`` returns ``PercentOff(15)``; ``"OFF500"`` returns
      ``AmountOff(500)``. A code is an upper-case prefix followed by digits. Subclasses claim a
      prefix with a class keyword, ``class PercentOff(Discount, code_prefix="PCT")``, so new
      discount types work with ``from_code`` without editing ``Discount``.
      Malformed or unknown codes raise ``ValueError`` that mentions the code.
    """


class PercentOff(Discount):
    """Level 2: ``PercentOff(percent)`` takes ``percent`` % off the subtotal.

    ``percent`` is an ``int`` from 1 to 100 (else ``ValueError``), exposed as ``.percent``.
    """


class AmountOff(Discount):
    """Level 2: ``AmountOff(amount_cents)`` takes a fixed amount off the subtotal.

    ``amount_cents`` is an ``int`` above 0 (else ``ValueError``), exposed as ``.amount_cents``.
    """
