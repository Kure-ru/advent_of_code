#lang racket
(require racket/string
         racket/list)

;; ------------------------------------------
;; Helpers
;; ------------------------------------------

;; String -> Boolean
(define (string-blank? s)
  (for/and ([ch (in-string s)])
    (char-whitespace? ch)))

;; (listof (listof X)) -> (listof (listof X))
(define (transpose rows)
  (apply map list rows))

;; (listof String) -> (listof (listof Char))
;; Pads each row so all rows become the same width.
(define (to-grid rows)
  (define width (apply max (map string-length rows)))
  (define (pad s)
    (string->list
     (string-append s (make-string (- width (string-length s)) #\space))))
  (map pad rows))

;; (listof Char) -> Boolean
(define (all-spaces? col)
  (andmap (λ (c) (char=? c #\space)) col))

;; (listof X) (X -> Boolean)
;; -> (listof (cons Boolean (listof X)))
;;
;; Python itertools.groupby equivalent.
;; Groups consecutive items sharing the same key.
;;
;; NOTE: Uses minimal controlled mutation to preserve algorithmic intent.
(define (groupby lst pred)
  (define groups '())
  (define current-group '())
  (define current-key #f)

  (for ([x lst])
    (define k (pred x))
    (cond
      [(eq? k current-key)
       (set! current-group (cons x current-group))]
      [else
       (when current-group
         (set! groups
               (cons (cons current-key (reverse current-group))
                     groups)))
       (set! current-group (list x))
       (set! current-key k)]))

  (when current-group
    (set! groups
          (cons (cons current-key (reverse current-group))
                groups)))

  (reverse groups))

;; (listof Char) -> Number
;; Extracts digits and converts to a number.
(define (col->number col)
  (string->number
   (list->string (filter char-numeric? col))))

;; (listof String) String -> Number
;; Takes numeric rows and bottom operator row and computes grand total.
(define (solve numeric-rows symbol-row)
  (define grid (to-grid numeric-rows))
  (define columns
    (reverse (transpose grid)))
  (define groups
    (filter (λ (g) (not (car g)))
            (groupby columns all-spaces?)))

  (define number-groups
    (map (λ (g)
           (map col->number (cdr g)))
         groups))

  (define operators
    (reverse (string-split symbol-row)))

  (define (eval-group nums op)
    (case (string-ref op 0)
      [(#\+) (apply + nums)]
      [(#\*) (apply * nums)]))

  (apply + (map eval-group number-groups operators)))

;; ------------------------------------------
;; Main
;; ------------------------------------------

(define lines
  (filter (λ (s) (not (string-blank? s)))
          (string-split (file->string "input.txt") "\n")))

(define numeric-rows (take lines (- (length lines) 1)))
(define symbol-row   (last lines))

(displayln (solve numeric-rows symbol-row))
