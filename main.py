from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.metrics import dp
from plyer import filechooser
from jnius import autoclass
from android.permissions import request_permissions, Permission
import os


class PhotoStatusApp(App):
    def build(self):
        self.photo_path = None

        layout = BoxLayout(
            orientation="vertical",
            padding=dp(20),
            spacing=dp(12)
        )

        title = Label(
            text="PhotoStatus",
            font_size="26sp",
            size_hint_y=None,
            height=dp(60)
        )
        layout.add_widget(title)

        self.status = Label(
            text="No photo selected",
            halign="center",
            valign="middle",
            size_hint_y=None,
            height=dp(75)
        )
        self.status.bind(
            size=lambda instance, value:
            setattr(instance, "text_size", value)
        )
        layout.add_widget(self.status)

        choose = Button(
            text="Choose a photo",
            size_hint_y=None,
            height=dp(54)
        )
        choose.bind(on_release=self.choose_photo)
        layout.add_widget(choose)

        show = Button(
            text="Show notification",
            size_hint_y=None,
            height=dp(54)
        )
        show.bind(on_release=self.show_notification)
        layout.add_widget(show)

        remove = Button(
            text="Remove notification",
            size_hint_y=None,
            height=dp(54)
        )
        remove.bind(on_release=self.remove_notification)
        layout.add_widget(remove)

        note = Label(
            text=(
                "Android only permits a small notification icon "
                "beside the clock. Your photo appears inside the "
                "expanded notification."
            ),
            font_size="13sp",
            halign="center",
            valign="middle"
        )
        note.bind(
            size=lambda instance, value:
            setattr(instance, "text_size", value)
        )
        layout.add_widget(note)

        return layout

    def choose_photo(self, *_):
        filechooser.open_file(
            on_selection=self.on_photo_selected,
            filters=["*.png", "*.jpg", "*.jpeg", "*.webp"]
        )

    def on_photo_selected(self, selection):
        if selection:
            self.photo_path = selection[0]
            self.status.text = "Selected: " + os.path.basename(
                self.photo_path
            )

    def show_notification(self, *_):
        try:
            self.status.text = "Checking notification permission..."
            request_permissions(
                [Permission.POST_NOTIFICATIONS],
                self._permission_result
            )
        except Exception as error:
            self._create_notification(str(error))

    def _permission_result(self, permissions, grants):
        if grants and all(grants):
            self._create_notification()
        else:
            self.status.text = (
                "Notification permission was not granted. "
                "Enable it in Android Settings."
            )

    def _create_notification(self, permission_error=None):
        try:
            PythonActivity = autoclass("org.kivy.android.PythonActivity")
            Context = autoclass("android.content.Context")
            BuildVersion = autoclass("android.os.Build$VERSION")
            NotificationChannel = autoclass(
                "android.app.NotificationChannel"
            )
            NotificationManager = autoclass(
                "android.app.NotificationManager"
            )
            Notification = autoclass("android.app.Notification")
            BitmapFactory = autoclass("android.graphics.BitmapFactory")
            Uri = autoclass("android.net.Uri")
            BigPictureStyle = autoclass(
                "android.app.Notification$BigPictureStyle"
            )

            activity = PythonActivity.mActivity
            channel_id = "photostatus_channel"
            manager = activity.getSystemService(
                Context.NOTIFICATION_SERVICE
            )

            if BuildVersion.SDK_INT >= 26:
                channel = NotificationChannel(
                    channel_id,
                    "PhotoStatus",
                    NotificationManager.IMPORTANCE_LOW
                )
                channel.setDescription(
                    "Persistent notification from PhotoStatus"
                )
                manager.createNotificationChannel(channel)
                builder = Notification.Builder(activity, channel_id)
            else:
                builder = Notification.Builder(activity)

            builder.setContentTitle("PhotoStatus")
            builder.setContentText("Your selected photo is ready.")
            builder.setSmallIcon(
                autoclass("android.R$drawable").ic_menu_camera
            )
            builder.setOngoing(True)
            builder.setAutoCancel(False)

            if self.photo_path:
                bitmap = None
                if self.photo_path.startswith("content://"):
                    stream = activity.getContentResolver().openInputStream(
                        Uri.parse(self.photo_path)
                    )
                    if stream:
                        bitmap = BitmapFactory.decodeStream(stream)
                        stream.close()
                else:
                    bitmap = BitmapFactory.decodeFile(self.photo_path)

                if bitmap is not None:
                    builder.setLargeIcon(bitmap)
                    style = BigPictureStyle()
                    style.bigPicture(bitmap)
                    style.setSummaryText("Selected photo")
                    builder.setStyle(style)

            manager.notify(1001, builder.build())
            self.status.text = (
                "Notification is active. Expand it to view your photo."
            )
        except Exception as error:
            self.status.text = "Notification error: " + str(error)

    def remove_notification(self, *_):
        try:
            PythonActivity = autoclass("org.kivy.android.PythonActivity")
            Context = autoclass("android.content.Context")
            activity = PythonActivity.mActivity
            manager = activity.getSystemService(
                Context.NOTIFICATION_SERVICE
            )
            manager.cancel(1001)
            self.status.text = "Notification removed."
        except Exception as error:
            self.status.text = "Could not remove notification: " + str(error)


if __name__ == "__main__":
    PhotoStatusApp().run()
