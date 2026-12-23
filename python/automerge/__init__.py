#!/usr/bin/env python3


from ._backend import (
    Document,
    DocumentTransaction,
    Mapping,
    MappingTransaction,
    Sequence,
    SequenceTransaction,
    transaction,
    entries,
    init,
    load,
    load_with_options,
    save,
    fork,
    merge,
    Change,
    apply_changes,
    get_last_local_change,
    Counter,
    CounterTransaction,
    Text,
    TextTransaction,
    LoadOptions,
    OnPartialLoad,
    VerificationMode
)

__all__ = [
    "Document",
    "Mapping",
    "Sequence",
    "transaction",
    "entries",
    "init",
    "load",
    "load_with_options",
    "save",
    "fork",
    "merge",
    "Change",
    "apply_changes",
    "get_last_local_change",
    "Counter",
    "Text",
    "LoadOptions",
    "OnPartialLoad",
    "VerificationMode"
]


def dump(doc: Document):
    if isinstance(doc, Mapping | MappingTransaction):
        res = {}
        for name, value in entries(doc):
            if isinstance(value, Document | DocumentTransaction):
                value = dump(value)
            elif isinstance(value, Counter | CounterTransaction):
                value = value.get()
            elif isinstance(value, Text | TextTransaction):
                value = str(value)
            res[name] = value
    else:  # sequence
        res = []
        for value in doc:
            if isinstance(value, Document | DocumentTransaction):
                value = dump(value)
            elif isinstance(value, Counter | CounterTransaction):
                value = value.get()
            elif isinstance(value, Text | TextTransaction):
                value = str(value)
            res.append(value)

    return res
