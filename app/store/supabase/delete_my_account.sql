-- Find Your Mat-ch: in-app "Delete my account and photos" (Apple App Review 5.1.1(v); docs/fym/MY-COLLECTION-SPEC.md 7).
-- Run once in the Supabase SQL editor of project pykkotvkuqjzuhdrgdaw. The app calls supabase.rpc('delete_my_account') with the
-- signed-in user's session; the function can only ever delete the caller's own sign-in (auth.uid()).
-- Photos are never uploaded (they stay on the device and are wiped by the app), so there is no storage to clear here.
create or replace function public.delete_my_account()
returns void
language plpgsql
security definer
set search_path = public, auth
as $$
begin
  if auth.uid() is null then
    raise exception 'not signed in';
  end if;
  delete from auth.users where id = auth.uid();
end;
$$;
revoke all on function public.delete_my_account() from public, anon;
grant execute on function public.delete_my_account() to authenticated;
