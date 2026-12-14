//go:build unix

package app

import (
	"bytes"
	"errors"
	"os"
	"path/filepath"
	"strings"
	"testing"
)

func TestResetCLIRejectsExplicitlyEmptyProgress(t *testing.T) {
	for _, layout := range []struct {
		name        string
		directories []string
	}{
		{"current", []string{"clisati"}},
		{"historical", []string{"cli-drill"}},
		{"coexisting", []string{"clisati", "cli-drill"}},
	} {
		for _, flag := range []struct {
			name string
			args []string
		}{
			{"equals", []string{"--progress="}},
			{"separate", []string{"--progress", ""}},
		} {
			for _, before := range []bool{false, true} {
				position := "after"
				lang, diagnostic := "en", "--progress requires a non-empty path"
				if before {
					position = "before"
					lang, diagnostic = "fr", "--progress exige un chemin non vide"
				}
				t.Run(layout.name+"/"+flag.name+"/"+position, func(t *testing.T) {
					base := t.TempDir()
					t.Setenv("XDG_DATA_HOME", base)
					var paths []string
					for _, directory := range layout.directories {
						dir := filepath.Join(base, directory)
						for name, contents := range map[string]string{
							"progress.json":    cliHistory,
							"preferences.json": `{"version":1,"language":"` + lang + `"}`,
							"neighbor":         "untouched",
						} {
							path := filepath.Join(dir, name)
							writeAppTestFileContent(t, path, contents)
							paths = append(paths, path)
						}
					}
					unchanged := watchDataFiles(t, paths...)
					args := append([]string{"reset", "--yes"}, flag.args...)
					if before {
						args = append(append([]string{}, flag.args...), "reset", "--yes")
					}
					out, _, err := runDataDirectoryCommand(t, args...)
					var status interface{ ExitCode() int }
					if !errors.As(err, &status) || status.ExitCode() != 1 || !strings.Contains(err.Error(), diagnostic) {
						t.Errorf("expected localized refusal and code 1, got %v, output %q", err, out)
					}
					unchanged(t)
				})
			}
		}
	}
}

func TestEmptyProgressOptionAcrossCLI(t *testing.T) {
	t.Setenv("XDG_DATA_HOME", t.TempDir())
	writeAppTestFileContent(t, testProgressFile(), cliHistory)
	writeAppTestFileContent(t, testPreferencesFile(), `{"version":1,"language":"en"}`)
	unchanged := watchDataFiles(t, testProgressFile(), testPreferencesFile())
	for _, args := range [][]string{
		{"--progress="}, {"train", "--progress="}, {"stats", "--progress="},
		{"prefs", "--progress=", "--language", "fr"},
	} {
		out, _, err := runDataDirectoryCommand(t, args...)
		if err == nil || !strings.Contains(err.Error(), "--progress requires a non-empty path") {
			t.Errorf("%v: expected refusal, got %q (%v)", args, out, err)
		}
	}
	for _, tc := range []struct {
		args []string
		want string
	}{
		{[]string{"--help", "--progress="}, "Usage:"},
		{[]string{"reset", "--progress=", "--help"}, "Usage:"},
		{[]string{"--progress=", "help", "reset"}, "Usage:"},
		{[]string{"--progress=", "--version"}, "clisati version fixture"},
		{[]string{"chapters", "--progress="}, "Lesson"},
	} {
		var out bytes.Buffer
		cmd := NewRootCommandForArgs(Options{DefaultFS: dataDirectoryLesson(), Version: "fixture", Out: &out}, tc.args)
		cmd.SetErr(&out)
		if err := cmd.Execute(); err != nil || !strings.Contains(out.String(), tc.want) {
			t.Errorf("%v: got %q (%v), want %q", tc.args, &out, err, tc.want)
		}
	}
	unchanged(t)
}

func watchDataFiles(t *testing.T, paths ...string) func(*testing.T) {
	t.Helper()
	type fileState struct {
		data []byte
		info os.FileInfo
	}
	before := make(map[string]fileState, len(paths))
	for _, path := range paths {
		data, err := os.ReadFile(path)
		if err != nil {
			t.Fatal(err)
		}
		info, err := os.Lstat(path)
		if err != nil {
			t.Fatal(err)
		}
		before[path] = fileState{data, info}
	}
	return func(t *testing.T) {
		t.Helper()
		for path, previous := range before {
			data, readErr := os.ReadFile(path)
			info, statErr := os.Lstat(path)
			if readErr != nil || statErr != nil || !bytes.Equal(data, previous.data) || !os.SameFile(info, previous.info) {
				t.Errorf("bytes or inode changed at %s (read: %v, stat: %v)", path, readErr, statErr)
			}
		}
	}
}

func TestResetCLIRefusesForeignDataInBothLanguages(t *testing.T) {
	for _, language := range []string{"en", "fr"} {
		t.Run(language, func(t *testing.T) {
			prefs := `{"version":1,"language":"` + language + `","enabled_tools":["git"],"default_difficulty":"advanced"}`
			f := newCLIFixture(t, prefs)
			foreign := filepath.Join(filepath.Dir(f.prefs), "foreign.json")
			payload := `{"version":1,"token":"FOREIGN-PAYLOAD"}`
			if err := os.WriteFile(foreign, []byte(payload), 0o600); err != nil {
				t.Fatal(err)
			}
			err := f.command("reset", "--yes", "--progress", foreign).Execute()
			var status interface{ ExitCode() int }
			want := "not recognized as JSON v1 progress"
			if language == "fr" {
				want = "n’est pas reconnu comme une progression JSON v1"
			}
			if !errors.As(err, &status) || status.ExitCode() != 1 || !strings.Contains(err.Error(), want) {
				t.Errorf("expected localized refusal and code 1: %v", err)
			}
			if strings.Contains(f.out.String()+f.diagnostics.String(), "FOREIGN-PAYLOAD") ||
				(err != nil && strings.Contains(err.Error(), "FOREIGN-PAYLOAD")) {
				t.Error("diagnostic disclosed file contents")
			}
			assertNoResetSuccess(t, f)
			assertPreferencesBytes(t, foreign, []byte(payload))
			f.unchanged(t, prefs)
		})
	}
}

func TestResetCLIDefaultAndExplicitProgress(t *testing.T) {
	t.Setenv("XDG_DATA_HOME", t.TempDir())
	prefs := `{"version":1,"language":"fr","enabled_tools":["git"],"default_difficulty":"advanced"}`
	f := newCLIFixture(t, prefs)
	defaultPath := testProgressFile()
	if err := os.MkdirAll(filepath.Dir(defaultPath), 0o700); err != nil {
		t.Fatal(err)
	}
	if err := os.WriteFile(defaultPath, []byte(cliHistory), 0o600); err != nil {
		t.Fatal(err)
	}
	for _, args := range [][]string{{"reset"}, {"reset", "--yes", "--progress", defaultPath + ".absent"}, {"reset", "--yes"}, {"reset", "--yes", "--progress", f.progress}, {"reset", "--yes"}} {
		cmd := f.command()
		cmd.SetArgs(args)
		err := cmd.Execute()
		if len(args) == 1 {
			if err == nil || !strings.Contains(err.Error(), "nécessite --yes") {
				t.Fatalf("expected confirmation diagnostic: %v", err)
			}
			assertNoResetSuccess(t, f)
			assertPreferencesBytes(t, defaultPath, []byte(cliHistory))
			f.unchanged(t, prefs)
			continue
		}
		if err != nil || !strings.Contains(f.out.String(), "Progression réinitialisée.") {
			t.Fatalf("expected localized success for %v: %q (%v)", args, f.out.String(), err)
		}
		if len(args) == 4 && args[3] == defaultPath+".absent" {
			assertPreferencesBytes(t, defaultPath, []byte(cliHistory))
			assertDataPathAbsent(t, defaultPath+".absent")
			continue
		}
		if _, err := os.Lstat(defaultPath); !errors.Is(err, os.ErrNotExist) {
			t.Fatalf("default path not reset: %v", err)
		}
		assertPreferencesBytes(t, f.prefs, []byte(prefs))
	}
	if _, err := os.Lstat(f.progress); !errors.Is(err, os.ErrNotExist) {
		t.Fatalf("explicit progress not reset: %v", err)
	}
}

func TestResetCLIProtectsPreferencesAliases(t *testing.T) {
	prefs := `{"version":1,"language":"fr","enabled_tools":["git"],"default_difficulty":"advanced"}`
	f := newCLIFixture(t, prefs)
	dir := filepath.Dir(f.prefs)
	subdir := filepath.Join(dir, "subdir")
	if err := os.Mkdir(subdir, 0o700); err != nil {
		t.Fatal(err)
	}
	alias := filepath.Join(dir, "parent-alias")
	link := filepath.Join(dir, "pref-link")
	hard := filepath.Join(dir, "pref-hard")
	for path, target := range map[string]string{alias: dir, link: f.prefs} {
		if err := os.Symlink(target, path); err != nil {
			t.Fatal(err)
		}
	}
	if err := os.Link(f.prefs, hard); err != nil {
		t.Fatal(err)
	}
	for _, target := range []string{f.prefs, dir + "/./preferences.json", subdir + "/../preferences.json", alias + "/preferences.json", link, hard} {
		err := f.command("reset", "--yes", "--progress", target).Execute()
		var status interface{ ExitCode() int }
		if !errors.As(err, &status) || status.ExitCode() != 1 || !strings.Contains(err.Error(), "ne peut pas viser le fichier de préférences") {
			t.Errorf("expected preference collision for %s: %v", target, err)
		}
		assertNoResetSuccess(t, f)
		f.unchanged(t, prefs)
		assertPreferencesBytes(t, hard, []byte(prefs))
		for path, want := range map[string]string{alias: dir, link: f.prefs} {
			if got, err := os.Readlink(path); err != nil || got != want {
				t.Fatalf("expected intact symlink at %s: %q (%v)", path, got, err)
			}
		}
	}
}

func assertNoResetSuccess(t *testing.T, f *cliFixture) {
	t.Helper()
	output := f.out.String() + f.diagnostics.String()
	if strings.Contains(output, "Progress reset.") || strings.Contains(output, "Progression réinitialisée.") {
		t.Errorf("refusal reported success: %q", output)
	}
}
