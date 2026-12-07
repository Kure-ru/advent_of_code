#lang racket

(require racket/file
         racket/list
         racket/string
         racket/set)

(define-struct grid (x y val) #:transparent)

(define raw-grid  (map string->list (string-split (file->string "input.txt") "\n")))
(define rows (length raw-grid))
(define cols (length (first raw-grid)))


(define (file->struct-grid raw-grid)
  (for*/list ([y (in-range rows)]
              [x (in-range cols)])
    (make-grid x y (list-ref (list-ref raw-grid y) x))))

(define GRID (file->struct-grid raw-grid))

(define grid-hash
    (for/hash ([g GRID])
        (values (cons (grid-x g) (grid-y g))
            (grid-val g))))

(define start (hash-ref grid-hash (cons (/ (- cols 1) 2) 0)))

(define (in-bounds? x y)
    (and (>= 0 x) (< x cols) (>= 0 y) (< y rows)))

;; replace '.' by a '|' at y - 1 below a given position
 (define(extend-beam! key)
    (when (in-bounds? (car key) (cdr key))
        (when (eq? (hash-ref grid-hash key) #\.)
        (hash-set! grid-hash key #\|))))


(define (run-tachyon key)
        (print key)
    (when (hash-has-key? grid-hash key)
        (let ([val (hash-ref grid-hash key)])
            (cond [(eq? val #\. ) (run-tachyon (cons (car key)  (add1 (cdr key))))]
                  [(or (eq? val #\|) (eq? val #\S))
                    (extend-beam! (cons (car key) (sub1 (cdr key))))
                    (run-tachyon (cons (car key)  (add1 (cdr key))))]
                  [(eq? val #\^)
                    (extend-beam! (cons (sub1 (car key)) (cdr key)))
                    (extend-beam! (cons (add1 (car key)) (sub1 (cdr key))))
                    (run-tachyon (cons (car key)  (add1 (cdr key))))))))

(run-tachyon start)

(for ([y (in-range rows)])
  (for ([x (in-range cols)])
    (display (hash-ref grid-hash (cons x y))))
  (newline))