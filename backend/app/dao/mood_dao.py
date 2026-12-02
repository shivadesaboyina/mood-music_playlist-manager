from app.config import supabase


class MoodDAO:

    def get_all(self):
        response = (
            supabase
            .table("moods")
            .select("*")
            .order("id")
            .execute()
        )

        return response.data or []


    def get_by_id(self, mood_id):
        response = (
            supabase
            .table("moods")
            .select("*")
            .eq("id", mood_id)
            .execute()
        )

        data = response.data or []

        return data[0] if data else None


    def get_by_name(self, name):
        response = (
            supabase
            .table("moods")
            .select("*")
            .ilike("name", name)
            .execute()
        )

        data = response.data or []

        return data[0] if data else None