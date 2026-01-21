# How to Get Your APK File using GitHub (easiest way)

Since you cannot build Android apps on your PC without heavy tools, we will use **GitHub Actions** to build it for you in the cloud for free.

## Steps:
1.  **Create a GitHub Account**: Go to github.com and sign up if you haven't.
2.  **Create a New Repository**: Name it "HijriCalendar" (Public or Private).
3.  **Upload Files**:
    *   Go to your new repository.
    *   Click "Add file" -> "Upload files".
    *   Drag and drop ALL the files/folders inside the `mobile_app` folder (including the `.github` folder!).
    *   Click "Commit changes".
4.  **Wait for Build**:
    *   Click on the **"Actions"** tab in your repository.
    *   You will see a workflow named "Build APK" running (yellow circle).
    *   Wait for it to turn green (check mark).
5.  **Download APK**:
    *   Click on the completed "Build APK" run.
    *   Scroll down to the **"Artifacts"** section.
    *   Click on **"HijriCalendar_APK"** to download your app!

This produces a real, installable Android App file.
