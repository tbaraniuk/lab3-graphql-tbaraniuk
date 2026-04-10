from strawberry.dataloader import DataLoader


class NoteLoader:
    def __init__(self, notes_service):
        self.notes_service = notes_service

    async def batch_load_by_user_ids(self, user_ids: list[str]):
        notes = self.notes_service.get_notes_by_user_ids(user_ids)

        notes_map: dict[str, list] = {}
        for note in notes:
            notes_map.setdefault(note.user_id, []).append(note)

        return [notes_map.get(uid, []) for uid in user_ids]


def create_notes_loader(notes_service) -> DataLoader:
    loader = NoteLoader(notes_service)
    return DataLoader(load_fn=loader.batch_load_by_user_ids)
