from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path, re_path
from django.views.i18n import JavaScriptCatalog
from django_js_reverse.views import urls_js

from repomaker.models.backblaze import B2Storage
from repomaker.models.filebase import FilebaseStorage
from repomaker.models.rclonesupportedstorage import RcloneStorage
from repomaker.models.storage import GitStorage, S3Storage, SshStorage
from repomaker.views import media_serve
from repomaker.views.apk import ApkPointerDeleteView, ApkUploadView
from repomaker.views.app import (
    AppDeleteView,
    AppDetailView,
    AppEditView,
    AppFeatureGraphicDeleteView,
    AppTranslationCreateView,
)
from repomaker.views.b2storage import (
    B2StorageCreate,
    B2StorageDelete,
    B2StorageDetail,
    B2StorageUpdate,
)
from repomaker.views.filebasestorage import (
    FilebaseStorageCreate,
    FilebaseStorageDelete,
    FilebaseStorageDetail,
    FilebaseStorageUpdate,
)
from repomaker.views.gitstorage import (
    GitStorageCreate,
    GitStorageDelete,
    GitStorageDetail,
    GitStorageUpdate,
)
from repomaker.views.rclonesupportedstorage import (
    RcloneStorageCreate,
    RcloneStorageDelete,
    RcloneStorageDetail,
    RcloneStorageUpdate,
)
from repomaker.views.remoterepository import (
    AppRemoteAddView,
    RemoteAppImportView,
    RemoteAppImportViewScreenshots,
    RemoteRepositoryCreateView,
)
from repomaker.views.repository import (
    RepositoryCreateView,
    RepositoryDeleteView,
    RepositoryListView,
    RepositoryUpdateView,
    RepositoryView,
)
from repomaker.views.s3storage import (
    S3StorageCreate,
    S3StorageDelete,
    S3StorageDetail,
    S3StorageUpdate,
)
from repomaker.views.screenshot import ScreenshotDeleteView
from repomaker.views.sendrepolinktoappiverse import appiverseio_submit
from repomaker.views.sshstorage import (
    SshStorageCreate,
    SshStorageDelete,
    SshStorageDetail,
    SshStorageUpdate,
)
from repomaker.views.storage import StorageAddView

from . import views

urlpatterns = [
    re_path(r"^admin/", admin.site.urls),
    re_path(r"^tinymce/", include("tinymce.urls")),
    re_path(r"^jsreverse/$", urls_js, name="js_reverse"),
    re_path(
        r"^%s(?P<path>.*)$" % settings.MEDIA_URL[1:],
        media_serve,
        {"document_root": settings.MEDIA_ROOT},
        name="media",
    ),
    # JavaScript Internationalisation
    re_path(
        r"^jsi18n/$",
        JavaScriptCatalog.as_view(packages=["repomaker"]),
        name="javascript-catalog",
    ),
    # Repo
    re_path(r"^$", RepositoryListView.as_view(), name="index"),
    re_path(r"^add$", RepositoryCreateView.as_view(), name="add_repo"),
    re_path(r"^(?P<repo_id>[0-9]+)/$", RepositoryView.as_view(), name="repo"),
    re_path(
        r"^(?P<repo_id>[0-9]+)/edit/$", RepositoryUpdateView.as_view(), name="edit_repo"
    ),
    re_path(
        r"^(?P<repo_id>[0-9]+)/delete/$",
        RepositoryDeleteView.as_view(),
        name="delete_repo",
    ),
    # Remote Repo
    re_path(
        r"^remote/add$", RemoteRepositoryCreateView.as_view(), name="add_remote_repo"
    ),
    re_path(
        r"^remote/(?P<remote_repo_id>[0-9]+)/update/$",
        views.remote_update,
        name="remote_update",
    ),
    # App
    re_path(
        r"^(?P<repo_id>[0-9]+)/app/add/$", AppRemoteAddView.as_view(), name="add_app"
    ),
    re_path(
        r"^(?P<repo_id>[0-9]+)/remote-app/(?P<remote_repo_id>[0-9]+)/add/$",
        AppRemoteAddView.as_view(),
        name="add_app",
    ),
    re_path(
        r"^(?P<repo_id>[0-9]+)/remote-app/add/category/(?P<category_id>[0-9]+)/$",
        AppRemoteAddView.as_view(),
        name="add_app_with_category",
    ),
    re_path(
        r"^(?P<repo_id>[0-9]+)/remote-app/(?P<remote_repo_id>[0-9]+)/add/"
        + r"category/(?P<category_id>[0-9]+)/$",
        AppRemoteAddView.as_view(),
        name="add_app_with_category",
    ),
    # Remote App Details
    re_path(
        r"^(?P<repo_id>[0-9]+)/remote-app/(?P<remote_repo_id>[0-9]+)/(?P<app_id>[0-9]+)"
        + r"/lang/(?P<lang>[a-zA-Z_-]+)/$",
        RemoteAppImportView.as_view(),
        name="add_remote_app",
    ),
    re_path(
        r"^(?P<repo_id>[0-9]+)/remote-app/(?P<remote_repo_id>[0-9]+)/(?P<app_id>[0-9]+)"
        + r"/lang/(?P<lang>[a-zA-Z_-]+)/screenshots/$",
        RemoteAppImportViewScreenshots.as_view(),
        name="add_remote_app_screenshots",
    ),
    # App Detail and Edit
    re_path(
        r"^(?P<repo_id>[0-9]+)/app/(?P<app_id>[0-9]+)/$",
        AppDetailView.as_view(),
        name="app",
    ),
    re_path(
        r"^(?P<repo_id>[0-9]+)/app/(?P<app_id>[0-9]+)/lang/(?P<lang>[a-zA-Z_-]+)/$",
        AppDetailView.as_view(),
        name="app",
    ),
    re_path(
        r"^(?P<repo_id>[0-9]+)/app/(?P<app_id>[0-9]+)/lang/(?P<lang>[a-zA-Z_-]+)/edit/$",
        AppEditView.as_view(),
        name="app_edit",
    ),
    re_path(
        r"^(?P<repo_id>[0-9]+)/app/(?P<app_id>[0-9]+)/add/lang/$",
        AppTranslationCreateView.as_view(),
        name="app_add_lang",
    ),
    # App Delete
    re_path(
        r"^(?P<repo_id>[0-9]+)/app/(?P<app_id>[0-9]+)/delete/$",
        AppDeleteView.as_view(),
        name="delete_app",
    ),
    # Feature Graphic Delete
    re_path(
        r"^(?P<repo_id>[0-9]+)/app/(?P<app_id>[0-9]+)/feature_graphic/delete/$",
        AppFeatureGraphicDeleteView.as_view(),
        name="delete_feature_graphic",
    ),
    # App Screenshots
    re_path(
        r"^(?P<repo_id>[0-9]+)/app/(?P<app_id>[0-9]+)/screenshot/(?P<s_id>[0-9]+)/delete/$",
        ScreenshotDeleteView.as_view(),
        name="screenshot_delete",
    ),
    # Apks
    re_path(
        r"^(?P<repo_id>[0-9]+)/app/apk/upload/$",
        ApkUploadView.as_view(),
        name="apk_upload",
    ),
    re_path(
        r"^(?P<repo_id>[0-9]+)/app/(?P<app_id>[0-9]+)/apk/(?P<pk>[0-9]+)/delete/$",
        ApkPointerDeleteView.as_view(),
        name="apk_delete",
    ),
    # Repo Operations
    re_path(r"^(?P<repo_id>[0-9]+)/update/$$", views.update, name="update"),
    re_path(r"^(?P<repo_id>[0-9]+)/publish/$$", views.publish, name="publish"),
    # Storages
    re_path(
        r"^(?P<repo_id>[0-9]+)/storage/add/$",
        StorageAddView.as_view(),
        name="storage_add",
    ),
    # S3 Storage
    re_path(
        r"^(?P<repo_id>[0-9]+)/storage/s3/add/$",
        S3StorageCreate.as_view(),
        name=S3Storage.add_url_name,
    ),
    re_path(
        r"^(?P<repo_id>[0-9]+)/storage/s3/(?P<pk>[0-9]+)/$",
        S3StorageDetail.as_view(),
        name=S3Storage.detail_url_name,
    ),
    re_path(
        r"^(?P<repo_id>[0-9]+)/storage/s3/(?P<pk>[0-9]+)/edit/$",
        S3StorageUpdate.as_view(),
        name=S3Storage.edit_url_name,
    ),
    re_path(
        r"^(?P<repo_id>[0-9]+)/storage/s3/(?P<pk>[0-9]+)/delete/$",
        S3StorageDelete.as_view(),
        name=S3Storage.delete_url_name,
    ),
    # B2 Storage
    re_path(
        r"^(?P<repo_id>[0-9]+)/storage/b2/add/$",
        B2StorageCreate.as_view(),
        name=B2Storage.add_url_name,
    ),
    re_path(
        r"^(?P<repo_id>[0-9]+)/storage/b2/(?P<pk>[0-9]+)/$",
        B2StorageDetail.as_view(),
        name=B2Storage.detail_url_name,
    ),
    re_path(
        r"^(?P<repo_id>[0-9]+)/storage/b2/(?P<pk>[0-9]+)/edit/$",
        B2StorageUpdate.as_view(),
        name=B2Storage.edit_url_name,
    ),
    re_path(
        r"^(?P<repo_id>[0-9]+)/storage/b2/(?P<pk>[0-9]+)/delete/$",
        B2StorageDelete.as_view(),
        name=B2Storage.delete_url_name,
    ),
    # Filebase Storage
    re_path(
        r"^(?P<repo_id>[0-9]+)/storage/filebase/add/$",
        FilebaseStorageCreate.as_view(),
        name=FilebaseStorage.add_url_name,
    ),
    re_path(
        r"^(?P<repo_id>[0-9]+)/storage/filebase/(?P<pk>[0-9]+)/$",
        FilebaseStorageDetail.as_view(),
        name=FilebaseStorage.detail_url_name,
    ),
    re_path(
        r"^(?P<repo_id>[0-9]+)/storage/filebase/(?P<pk>[0-9]+)/edit/$",
        FilebaseStorageUpdate.as_view(),
        name=FilebaseStorage.edit_url_name,
    ),
    re_path(
        r"^(?P<repo_id>[0-9]+)/storage/filebase/(?P<pk>[0-9]+)/delete/$",
        FilebaseStorageDelete.as_view(),
        name=FilebaseStorage.delete_url_name,
    ),
    # Rclone Supported Storage
    re_path(
        r"^(?P<repo_id>[0-9]+)/storage/rclone/add/$",
        RcloneStorageCreate.as_view(),
        name=RcloneStorage.add_url_name,
    ),
    re_path(
        r"^(?P<repo_id>[0-9]+)/storage/rclone/(?P<pk>[0-9]+)/$",
        RcloneStorageDetail.as_view(),
        name=RcloneStorage.detail_url_name,
    ),
    re_path(
        r"^(?P<repo_id>[0-9]+)/storage/rclone/(?P<pk>[0-9]+)/edit/$",
        RcloneStorageUpdate.as_view(),
        name=RcloneStorage.edit_url_name,
    ),
    re_path(
        r"^(?P<repo_id>[0-9]+)/storage/rclone/(?P<pk>[0-9]+)/delete/$",
        RcloneStorageDelete.as_view(),
        name=RcloneStorage.delete_url_name,
    ),
    # SSH Storage
    re_path(
        r"^(?P<repo_id>[0-9]+)/storage/ssh/add/$",
        SshStorageCreate.as_view(),
        name=SshStorage.add_url_name,
    ),
    re_path(
        r"^(?P<repo_id>[0-9]+)/storage/ssh/(?P<pk>[0-9]+)/$",
        SshStorageDetail.as_view(),
        name=SshStorage.detail_url_name,
    ),
    re_path(
        r"^(?P<repo_id>[0-9]+)/storage/ssh/(?P<pk>[0-9]+)/edit/$",
        SshStorageUpdate.as_view(),
        name=SshStorage.edit_url_name,
    ),
    re_path(
        r"^(?P<repo_id>[0-9]+)/storage/ssh/(?P<pk>[0-9]+)/delete/$",
        SshStorageDelete.as_view(),
        name=SshStorage.delete_url_name,
    ),
    # Git Storage
    re_path(
        r"^(?P<repo_id>[0-9]+)/storage/git/add/$",
        GitStorageCreate.as_view(),
        name=GitStorage.add_url_name,
    ),
    re_path(
        r"^(?P<repo_id>[0-9]+)/storage/git/(?P<pk>[0-9]+)/$",
        GitStorageDetail.as_view(),
        name=GitStorage.detail_url_name,
    ),
    re_path(
        r"^(?P<repo_id>[0-9]+)/storage/git/(?P<pk>[0-9]+)/edit/$",
        GitStorageUpdate.as_view(),
        name=GitStorage.edit_url_name,
    ),
    re_path(
        r"^(?P<repo_id>[0-9]+)/storage/git/(?P<pk>[0-9]+)/delete/$",
        GitStorageDelete.as_view(),
        name=GitStorage.delete_url_name,
    ),
    # path that calls the function to send link to appiverse.io
    path(
        "share-repo-to-appiverse/", appiverseio_submit, name="share-repo-to-appiverse"
    ),
]

if not settings.SINGLE_USER_MODE:
    urlpatterns += [
        re_path(r"^accounts/", include("allauth.urls")),
    ]

if settings.DEBUG:
    import debug_toolbar

    urlpatterns += [
        re_path("__debug__/", include(debug_toolbar.urls)),
    ]


if not settings.DEBUG:
    import debug_toolbar

    urlpatterns += [
        re_path("__debug__/", include(debug_toolbar.urls)),
    ]


if settings.DEBUG:
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
