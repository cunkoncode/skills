"""Notes on bookings."""
import hashlib
import logging
import os
from abc import ABC, abstractmethod

log = logging.getLogger(__name__)

# Later we may keep notes in another place.
NOTE_BACKEND = os.environ.get("NOTE_BACKEND", "inline")
NOTE_CHECKSUM = os.environ.get("NOTE_CHECKSUM", "off")


class NoteService(ABC):
    @abstractmethod
    def prepare(self, note):
        ...


class InlineNoteService(NoteService):
    def __init__(self, validator):
        self.validator = validator

    def prepare(self, note):
        note = self.validator.validate(note)
        if NOTE_CHECKSUM == "on":
            log.info("note checksum %s", hashlib.sha256(note.encode()).hexdigest())
        return note


class NoteValidator:
    def validate(self, note):
        if note is None:
            return ""
        if not isinstance(note, str):
            return str(note)
        return note


class NoteServiceFactory:
    _services = {"inline": InlineNoteService}

    @classmethod
    def create(cls):
        return cls._services[NOTE_BACKEND](NoteValidator())
