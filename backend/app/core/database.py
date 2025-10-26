from supabase import create_client, Client
from app.core.config import settings

supabase: Client = create_client(settings.supabase_url, settings.supabase_key)
supabase_admin: Client = create_client(settings.supabase_url, settings.supabase_service_key)


def get_supabase() -> Client:
    """Get Supabase client for authenticated operations"""
    return supabase


def get_supabase_admin() -> Client:
    """Get Supabase admin client for admin operations"""
    return supabase_admin
