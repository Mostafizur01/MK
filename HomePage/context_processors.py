from .models import resume as ResumeModel


def global_resume(request):
    """Provide the first resume instance to all templates as `resume`.

    This avoids repeating the same query in every view and prevents
    rendering an empty href when no resume exists.
    """
    try:
        r = ResumeModel.objects.first()
    except Exception:
        r = None
    return {"resume": r}
