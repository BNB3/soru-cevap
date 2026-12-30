// Çözgü: tek dosyalık Windows uygulaması.
// Yalnızca bu bilgisayarda çalışan küçük bir sunucu açar, arayüzü Edge penceresinde gösterir.
//
//	Cozgu.exe          öğrencinin kullandığı uygulama
//	Cozgu.exe -takip   öğrencinin kayıtlarını izleme ekranı
package main

import (
	"embed"
	"encoding/json"
	"fmt"
	"io"
	"net"
	"net/http"
	"os"
	"os/exec"
	"path/filepath"
	"regexp"
	"sort"
	"sync"
	"sync/atomic"
	"time"
)

//go:embed web/index.html
var page []byte

//go:embed icerik/konular.json
var konular json.RawMessage

//go:embed icerik/testler.json
var testler json.RawMessage

// Hazır denemelerin kâğıt hâli. pdf.js üretir.
//
//go:embed pdf/*.pdf
var pdfler embed.FS

const shareName = "Cozgu-Kayitlar"

var (
	takip bool
	addr  = "127.0.0.1:47617"
	idRe  = regexp.MustCompile(`^[A-Za-z0-9_-]{1,80}$`)
	mu    sync.Mutex // dosya yazmalarını sıraya koyar
	idle  atomic.Int32
)

func dataDir() string {
	if d := os.Getenv("COZGU_DATA"); d != "" {
		return d
	}
	c, err := os.UserCacheDir() // Windows: %LOCALAPPDATA%
	if err != nil {
		c = "."
	}
	if takip {
		return filepath.Join(c, "Cozgu-Takip")
	}
	return filepath.Join(c, "Cozgu")
}

func resultsDir() string { return filepath.Join(dataDir(), "sonuclar") }

// Önce geçici dosyaya yazılır: elektrik kesilse bile eski kayıt bozulmaz.
func writeFile(p string, b []byte) error {
	if err := os.WriteFile(p+".tmp", b, 0o600); err != nil {
		return err
	}
	return os.Rename(p+".tmp", p)
}

type settings struct {
	Paylasim string `json:"paylasim"` // ortak (OneDrive vb.) klasör
}

func loadSettings() (s settings) {
	if b, err := os.ReadFile(filepath.Join(dataDir(), "ayar.json")); err == nil {
		json.Unmarshal(b, &s)
	}
	return
}

func readAttempts(dir string, into map[string]json.RawMessage) {
	files, _ := filepath.Glob(filepath.Join(dir, "*.json"))
	for _, f := range files {
		b, err := os.ReadFile(f)
		if id, e := attemptID(b); err == nil && e == nil {
			into[id] = b
		}
	}
}

func loadAttempts() []json.RawMessage {
	m := map[string]json.RawMessage{}
	if s := loadSettings(); takip && s.Paylasim != "" {
		readAttempts(filepath.Join(s.Paylasim, shareName), m)
	}
	readAttempts(resultsDir(), m)
	ids := make([]string, 0, len(m))
	for id := range m {
		ids = append(ids, id)
	}
	sort.Strings(ids) // kimlik tarihle başlar, yani eskiden yeniye
	out := make([]json.RawMessage, 0, len(ids))
	for _, id := range ids {
		out = append(out, m[id])
	}
	return out
}

func attemptID(b []byte) (string, error) {
	var a struct {
		ID      string                     `json:"id"`
		TestID  string                     `json:"testId"`
		Answers map[string]json.RawMessage `json:"answers"`
	}
	if err := json.Unmarshal(b, &a); err != nil {
		return "", err
	}
	if !idRe.MatchString(a.ID) || !idRe.MatchString(a.TestID) || a.Answers == nil {
		return "", fmt.Errorf("geçersiz kayıt")
	}
	return a.ID, nil
}

func saveAttempt(b []byte) (id string, err error) {
	if id, err = attemptID(b); err != nil {
		return
	}
	mu.Lock()
	defer mu.Unlock()
	return id, writeFile(filepath.Join(resultsDir(), id+".json"), b)
}

// Ortak klasörde eksik ya da eski olan kayıtları günceller.
// desen "*" bütün kayıtlara, bir kayıt kimliği yalnızca o kayda bakar.
func share(desen string) error {
	s := loadSettings()
	if takip || s.Paylasim == "" {
		return nil
	}
	mu.Lock()
	defer mu.Unlock()
	if _, err := os.Stat(s.Paylasim); err != nil {
		return fmt.Errorf("ortak klasör bulunamadı: %s", s.Paylasim)
	}
	dst := filepath.Join(s.Paylasim, shareName)
	if err := os.MkdirAll(dst, 0o700); err != nil {
		return err
	}
	files, _ := filepath.Glob(filepath.Join(resultsDir(), desen+".json"))
	if _, err := os.Stat(secimFile()); err == nil {
		files = append(files, secimFile())
	}
	for _, f := range files {
		p := filepath.Join(dst, filepath.Base(f))
		src, err := os.Stat(f)
		if err != nil {
			return err
		}
		if old, err := os.Stat(p); err == nil && old.Size() == src.Size() && !old.ModTime().Before(src.ModTime()) {
			continue
		}
		b, err := os.ReadFile(f)
		if err != nil {
			return err
		}
		if err := writeFile(p, b); err != nil {
			return err
		}
	}
	return nil
}

// Öğrencinin her ders için seçtiği "şu anki konu": ders adı -> konu kimliği.
func secimFile() string { return filepath.Join(dataDir(), "secim.json") }

func loadSecim() map[string]string {
	m := map[string]string{}
	p := secimFile()
	if s := loadSettings(); takip && s.Paylasim != "" {
		if ortak := filepath.Join(s.Paylasim, shareName, "secim.json"); fileExists(ortak) {
			p = ortak
		}
	}
	if b, err := os.ReadFile(p); err == nil {
		json.Unmarshal(b, &m)
	}
	if m == nil {
		m = map[string]string{}
	}
	return m
}

func fileExists(p string) bool {
	_, err := os.Stat(p)
	return err == nil
}

func saveSecim(b []byte) error {
	var m map[string]string
	if err := json.Unmarshal(b, &m); err != nil || m == nil || len(m) > 20 {
		return fmt.Errorf("geçersiz konu seçimi")
	}
	for _, id := range m {
		if !idRe.MatchString(id) {
			return fmt.Errorf("geçersiz konu seçimi")
		}
	}
	mu.Lock()
	defer mu.Unlock()
	return writeFile(secimFile(), b)
}

type odevler struct {
	Tarih string            `json:"tarih"` // en yeni liste geçerlidir
	Liste []json.RawMessage `json:"liste"`
}

func readOdev(dir string) (o odevler) {
	if b, err := os.ReadFile(filepath.Join(dir, "odev.json")); err == nil {
		json.Unmarshal(b, &o)
	}
	return
}

func loadOdev() odevler {
	o := readOdev(dataDir())
	if s := loadSettings(); s.Paylasim != "" {
		if p := readOdev(filepath.Join(s.Paylasim, shareName)); p.Tarih > o.Tarih {
			o = p
		}
	}
	if o.Liste == nil {
		o.Liste = []json.RawMessage{}
	}
	return o
}

func saveOdev(b []byte) error {
	var o odevler
	if err := json.Unmarshal(b, &o); err != nil || o.Tarih == "" || o.Liste == nil {
		return fmt.Errorf("geçersiz ödev listesi")
	}
	mu.Lock()
	defer mu.Unlock()
	if err := writeFile(filepath.Join(dataDir(), "odev.json"), b); err != nil {
		return err
	}
	if s := loadSettings(); takip && s.Paylasim != "" {
		dst := filepath.Join(s.Paylasim, shareName)
		if err := os.MkdirAll(dst, 0o700); err != nil {
			return err
		}
		return writeFile(filepath.Join(dst, "odev.json"), b)
	}
	return nil
}

func writeJSON(w http.ResponseWriter, v any) {
	w.Header().Set("Content-Type", "application/json; charset=utf-8")
	w.Header().Set("Cache-Control", "no-store")
	json.NewEncoder(w).Encode(v)
}

func errText(err error) string {
	if err == nil {
		return ""
	}
	return err.Error()
}

func handler() http.Handler {
	m := http.NewServeMux()
	m.HandleFunc("GET /{$}", func(w http.ResponseWriter, r *http.Request) {
		w.Header().Set("Content-Type", "text/html; charset=utf-8")
		w.Header().Set("Cache-Control", "no-store")
		w.Header().Set("X-Frame-Options", "DENY")
		w.Write(page)
	})
	m.HandleFunc("GET /pdf/{ad}", func(w http.ResponseWriter, r *http.Request) {
		b, err := pdfler.ReadFile("pdf/" + r.PathValue("ad"))
		if err != nil {
			http.NotFound(w, r)
			return
		}
		w.Header().Set("Content-Type", "application/pdf")
		w.Header().Set("Content-Disposition", `attachment; filename="Cozgu-`+r.PathValue("ad")+`"`)
		w.Write(b)
	})
	m.HandleFunc("GET /api/ping", func(w http.ResponseWriter, r *http.Request) {
		writeJSON(w, map[string]bool{"ok": true})
	})
	m.HandleFunc("GET /api/state", func(w http.ResponseWriter, r *http.Request) {
		writeJSON(w, map[string]any{"takip": takip, "konular": konular, "testler": testler, "attempts": loadAttempts(), "odev": loadOdev(), "secim": loadSecim(),
			"dir": resultsDir(), "paylasim": loadSettings().Paylasim, "paylasimHata": errText(share("*"))})
	})
	post := func(path string, f func(b []byte) (any, error)) {
		m.HandleFunc("POST "+path, func(w http.ResponseWriter, r *http.Request) {
			b, err := io.ReadAll(http.MaxBytesReader(w, r.Body, 1<<20))
			var v any
			if err == nil {
				v, err = f(b)
			}
			if err != nil {
				http.Error(w, err.Error(), 400)
				return
			}
			writeJSON(w, v)
		})
	}
	post("/api/attempt", func(b []byte) (any, error) {
		id, err := saveAttempt(b)
		if err != nil {
			return nil, err
		}
		return map[string]string{"paylasimHata": errText(share(id))}, nil
	})
	post("/api/secim", func(b []byte) (any, error) {
		if err := saveSecim(b); err != nil {
			return nil, err
		}
		return map[string]string{"paylasimHata": errText(share("yok"))}, nil
	})
	post("/api/odev", func(b []byte) (any, error) { return map[string]bool{"ok": true}, saveOdev(b) })
	post("/api/ayar", func(b []byte) (any, error) {
		var s settings
		if err := json.Unmarshal(b, &s); err != nil {
			return nil, err
		}
		if s.Paylasim != "" {
			if i, err := os.Stat(s.Paylasim); err != nil || !i.IsDir() || !filepath.IsAbs(s.Paylasim) {
				return nil, fmt.Errorf("Bu klasör bulunamadı. Adresi kontrol et.")
			}
		}
		b, _ = json.Marshal(s)
		if err := writeFile(filepath.Join(dataDir(), "ayar.json"), b); err != nil {
			return nil, err
		}
		return map[string]string{"paylasimHata": errText(share("*"))}, nil
	})
	// Başka web sitelerinin bu adrese erişmesini engeller.
	return http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) {
		o := r.Header.Get("Origin")
		if r.Host != addr || (o != "" && o != "http://"+addr) {
			http.Error(w, "yasak", 403)
			return
		}
		idle.Store(0)
		m.ServeHTTP(w, r)
	})
}

func openWindow() {
	if os.Getenv("COZGU_NOWINDOW") != "" {
		return
	}
	url := "http://" + addr + "/"
	for _, env := range []string{"ProgramFiles(x86)", "ProgramFiles", "LOCALAPPDATA"} {
		for _, rel := range []string{`Microsoft\Edge\Application\msedge.exe`, `Google\Chrome\Application\chrome.exe`} {
			p := filepath.Join(os.Getenv(env), rel)
			if _, err := os.Stat(p); err == nil && os.Getenv(env) != "" {
				if exec.Command(p, "--app="+url, "--window-size=1100,820").Start() == nil {
					return
				}
			}
		}
	}
	exec.Command("rundll32", "url.dll,FileProtocolHandler", url).Start()
}

func main() {
	if len(os.Args) > 1 && os.Args[1] == "-takip" {
		takip, addr = true, "127.0.0.1:47618"
	}
	os.MkdirAll(resultsDir(), 0o700)
	l, err := net.Listen("tcp", addr)
	if err != nil { // Zaten açık: yalnızca pencereyi göster.
		openWindow()
		return
	}
	go func() {
		time.Sleep(200 * time.Millisecond)
		openWindow()
	}()
	// Pencere kapandıktan yaklaşık 5 dakika sonra kendini kapatır.
	go func() {
		for range time.Tick(30 * time.Second) {
			if idle.Add(1) > 10 {
				os.Exit(0)
			}
		}
	}()
	http.Serve(l, handler())
}
