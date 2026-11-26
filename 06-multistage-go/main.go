package main

import (
	"fmt"
	"log"
	"net/http"
	"os"
	"time"
)

func main() {
	inicio := time.Now().UTC().Format("2006-01-02 15:04:05 UTC")
	container, _ := os.Hostname()

	http.HandleFunc("/", func(w http.ResponseWriter, r *http.Request) {
		fmt.Fprintf(w, `<!doctype html>
<html lang="pt-BR">
  <head><meta charset="utf-8"><title>Status da plataforma</title></head>
  <body style="font-family: sans-serif; margin: 3rem;">
    <h1>Status da plataforma</h1>
    <p>Container: <strong>%s</strong></p>
    <p>No ar desde: <strong>%s</strong></p>
  </body>
</html>`, container, inicio)
	})

	log.Println("Status da plataforma ouvindo na porta 8080")
	log.Fatal(http.ListenAndServe(":8080", nil))
}
