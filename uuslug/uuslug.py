from __future__ import annotations

from collections.abc import Iterable

from django.db.models.base import ModelBase
from slugify import slugify as pyslugify

__all__ = ['slugify', 'uuslug']


def slugify(
    text,
    entities=True,
    decimal=True,
    hexadecimal=True,
    max_length=0,
    word_boundary=False,
    separator='-',
    save_order=False,
    stopwords: Iterable[str] = (),
    regex_pattern=None,
    lowercase=True,
    replacements: Iterable[Iterable[str]] = (),
    allow_unicode=False,
    *,
    replacement_stage='both',
    backend='auto',
    algorithm='legacy',
):
    """Make a slug. The default algorithm is legacy, so stored slugs stay put.

    ``algorithm='modern'`` opts into python-slugify's modern pipeline. Every
    slugify control is passed through by keyword. ``replacement_stage``,
    ``backend`` and ``algorithm`` are keyword-only, matching python-slugify.
    """
    return pyslugify(
        text,
        entities=entities,
        decimal=decimal,
        hexadecimal=hexadecimal,
        max_length=max_length,
        word_boundary=word_boundary,
        separator=separator,
        save_order=save_order,
        stopwords=stopwords,
        regex_pattern=regex_pattern,
        lowercase=lowercase,
        replacements=replacements,
        allow_unicode=allow_unicode,
        replacement_stage=replacement_stage,
        backend=backend,
        algorithm=algorithm,
    )


def uuslug(
    s,
    instance,
    entities=True,
    decimal=True,
    hexadecimal=True,
    slug_field='slug',
    filter_dict=None,
    start_no=1,
    max_length=0,
    word_boundary=False,
    separator='-',
    save_order=False,
    stopwords: Iterable[str] = (),
    regex_pattern=None,
    lowercase=True,
    replacements: Iterable[Iterable[str]] = (),
    allow_unicode=False,
    *,
    replacement_stage='both',
    backend='auto',
    algorithm='legacy',
):
    """Return a slug that is unique for ``instance``'s model.

    Pass an instance, not the model class. The slug is capped at the slug
    field's ``max_length``. A collision appends ``separator`` and a counter,
    shortening the base so the result still fits.
    """
    if isinstance(instance, ModelBase):
        raise Exception("Error: you must pass an instance to uuslug, not a model.")

    queryset = instance.__class__.objects.all()
    if filter_dict:
        queryset = queryset.filter(**filter_dict)
    if instance.pk:
        queryset = queryset.exclude(pk=instance.pk)

    slug_field_max_length = instance._meta.get_field(slug_field).max_length
    if not max_length or max_length > slug_field_max_length:
        max_length = slug_field_max_length

    slug = slugify(
        s,
        entities=entities,
        decimal=decimal,
        hexadecimal=hexadecimal,
        max_length=max_length,
        word_boundary=word_boundary,
        separator=separator,
        save_order=save_order,
        stopwords=stopwords,
        regex_pattern=regex_pattern,
        lowercase=lowercase,
        replacements=replacements,
        allow_unicode=allow_unicode,
        replacement_stage=replacement_stage,
        backend=backend,
        algorithm=algorithm,
    )

    new_slug = slug
    counter = start_no
    while queryset.filter(**{slug_field: new_slug}).exists():
        suffix = f'{separator}{counter}'
        # Cut the base, not the whole slug twice. Equivalent to the old
        # negative slice, and still fits separator + counter inside max_length.
        if len(slug) + len(suffix) > max_length:
            slug = slug[:max_length - len(suffix)]
        new_slug = f'{slug}{suffix}'
        counter += 1

    return new_slug
