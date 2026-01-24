<img width="1200" height="675" alt="image" src="https://github.com/user-attachments/assets/ff091571-6dc8-4f90-99b1-82ffafa45c51" />

= AMOURANTH RTX Engine — Developer Console
Zachary Robert Geurts <gzac5314@gmail.com>
v30.60 — January 24, 2026

The console is a simple, overlay-style developer tool that lets you type commands while the engine is running.  
It appears over the renderer when toggled (default key: `~` / grave accent) and shows recent log messages plus your input prompt.

Right now it's basic — the developer was a bit lazy and hasn't finished all the fancy features yet.  
But it does not works, and that's what counts.

=== How to Open & Use

Press `~` (grave accent key) — console slides down from the top.

- Type commands and press Enter to run them
- Up/Down arrow keys scroll through command history
- ESC or `~` again closes it
- Text input is active only when console is open

=== Current Commands

[cols="2,5",options="header"]
|===
| Command | Description

| help    | Shows this list of available commands
| mem     | Displays current buffer memory usage (GiB and percentage)
| fps     | Shows current frame rate estimate and totalTime
| gpu     | Prints the name of the selected physical device
| time    | Displays engine lifetime in seconds, milliseconds, microseconds, and FPS
| clear   | Clears the console history (keeps header)
| quit / exit | Logs shutdown message (main loop should handle actual exit)
|===

=== Current State & Known Limitations

The console is functional but still under construction.  
The developer got distracted by pink photons and ray tracing perf and hasn't added:

- Tab completion
- Command history search
- Variable inspection / tweaking
- In-game metrics graphs
- Script recording/playback
- Custom command registration

It's okay though — it still logs important stuff, shows memory usage, and lets you quit gracefully.  
More features coming when the developer stops staring at HDR output.

=== Visual Style

- Background: semi-transparent black (alpha 200)
- Text: deep sacred pink for general output
- Input prompt: bright white with blinking cursor
- Font: monospace (tries consola.ttf, then system fallbacks)
- Max 200 lines of history — oldest entries drop off

=== Integration

In main loop:

[source,cpp]
----
SDL3Input::pollEvents(...)  // processes console toggle (GRAVE key)
renderer->pew()
Console::render()           // draws overlay when open