import urllib.request
import urllib.parse
import http.cookiejar

from django.contrib.sites.models import Site
from django.shortcuts import render


def appiverseio_submit(request):
    """submit a repo to DAPPER registry"""

    appiverse_url = "https://appiverse.io/submit/"
    # Create a cookie jar to handle cookies (including CSRF token)
    cookie_jar = http.cookiejar.CookieJar()
    opener = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(
               cookie_jar))

    # content to display in case of failure
    failure_html_content = """
    <div style="text-align: center;">
    <p>Repository could not be submitted to
    <a href="https://appiverse.io/fdroid/">appiverse.io</a></p>
    <p>Try again later.</p>
    </div>
    """

    # prepare for csrf
    try:
        response = opener.open(appiverse_url)
    except Exception:
        # return HttpResponse("Check your internet settings and
        # try again later")
        data = {
            "failure": failure_html_content,
        }
        return render(request, "repomaker/failure.html", context=data)
    html = response.read().decode("utf-8")
    csrf_token = None
    start_index = html.find('name="csrfmiddlewaretoken" value="') + len(
        'name="csrfmiddlewaretoken" value="'
    )
    if start_index != -1:
        end_index = html.find('"', start_index)
        csrf_token = html[start_index:end_index]

    # send post
    data = {
        "csrfmiddlewaretoken": csrf_token,
        "name": request.POST.get("repo_name"),
        "fdroidRepoUrl": request.POST.get("repo_url"),
        "description": request.POST.get("repo_description"),
        "website": Site.objects.get_current().domain,
    }

    encoded_data = urllib.parse.urlencode(data).encode("utf-8")
    try:
        post_response = opener.open(appiverse_url, encoded_data)
    except Exception:
        data = {
            "failure": failure_html_content,
        }
        return render(request, "repomaker/failure.html", context=data)

    success_html_content = """
    <div style="text-align: center;">
    <p>Thanks for submitting a repository.</p>
    <p>Your submission has been added to our queue.</p>
    <p>
    Please note that <a href="https://appiverse.io/fdroid/">appiverse.io</a>
    reserves the right to ignore submissions and to delete already listed
    entries at any time without providing reasons.
    </p>
    </div>
    """

    data = {"success": success_html_content}

    return render(request, "repomaker/success.html", context=data)
