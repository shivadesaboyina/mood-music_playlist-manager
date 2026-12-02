from app.config import supabase


class SongDAO:

    def get_all(self):
        response = (
            supabase
            .table("songs")
            .select("*")
            .order("id")
            .execute()
        )

        return response.data or []


    def get_by_id(self, song_id):
        response = (
            supabase
            .table("songs")
            .select("*")
            .eq("id", song_id)
            .execute()
        )

        data = response.data or []

        return data[0] if data else None


    def search_by_title(self, title):
        response = (
            supabase
            .table("songs")
            .select("*")
            .ilike("title", f"%{title}%")
            .execute()
        )

        return response.data or []


    def create(self, title):
        response = (
            supabase
            .table("songs")
            .insert({
                "title": title
            })
            .execute()
        )

        data = response.data or []

        return data[0] if data else None


    def update(self, song_id, title):
        response = (
            supabase
            .table("songs")
            .update({
                "title": title
            })
            .eq("id", song_id)
            .execute()
        )

        data = response.data or []

        return data[0] if data else None


    def delete(self, song_id):
        response = (
            supabase
            .table("songs")
            .delete()
            .eq("id", song_id)
            .execute()
        )

        return True