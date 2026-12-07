#lang racket

(require racket/file
         racket/list
         racket/string)

; Source - https://stackoverflow.com/a
; Posted by Thomas Blankenhorn, modified by community. See post 'Timeline' for change history
; Retrieved 2025-12-06, License - CC BY-SA 4.0

(define (zip . lists)
  (if (null? lists)
      '()
      (apply map list lists)))


;; -------------------------------------------------------------------
;; Reading input
;; -------------------------------------------------------------------

(define input-text (file->string "input.txt"))

(define (parse-field f)
    (let ([n (string->number f)])
        (if (number? n)
             n
             (string->symbol f))))

(define line-lists
  (map (lambda (line)
         (map parse-field
              (string-split (string-trim line) #:repeat? #t)))
       (string-split input-text "\n" #:repeat? #t)))

(define problems (apply map list line-lists))


(define problem '(123 45 6 *))

(define (solve-problem p)
    (let ([operator (find-operator p)]
          [operands (find-numbers p)])
        (cond [(symbol=? '+ operator)
            (apply + operands)]
            [(symbol=? '* operator)
            (apply * operands)]
            [#t 0])))

(define (find-operator p)
    (last p))

(define (find-numbers p)
    (cdr (reverse p)))

(define (grand-total problems)
    (for/sum ([p problems])
        (solve-problem p)))


(find-numbers problem)

 (displayln (grand-total problems))

