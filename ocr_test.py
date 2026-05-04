import re
import string
from difflib import SequenceMatcher
import time

def normalize_text(s):
    s = s.lower()
    s = re.sub(r'[^a-z0-9\s]', '', s)
    s = re.sub(r'\s+', ' ', s)
    return s.strip()

def clean_ocr_output(text):
    lines = text.split('\n')
    lines = [line.strip() for line in lines if line.strip()]
    return ' '.join(lines)

def calculate_similarity(original, recognized):
    original_norm = normalize_text(original)
    recognized_norm = normalize_text(recognized)
    
    ratio = SequenceMatcher(None, original_norm, recognized_norm).ratio()
    return ratio * 100

def calculate_char_error_rate(original, recognized):
    original_norm = normalize_text(original)
    recognized_norm = normalize_text(recognized)
    
    max_len = max(len(original_norm), len(recognized_norm))
    if max_len == 0:
        return 0
    
    errors = sum(1 for a, b in zip(original_norm, recognized_norm) if a != b)
    errors += abs(len(original_norm) - len(recognized_norm))
    
    return (errors / max_len) * 100

def calculate_word_error_rate(original, recognized):
    original_words = normalize_text(original).split()
    recognized_words = normalize_text(recognized).split()
    
    max_words = max(len(original_words), len(recognized_words))
    if max_words == 0:
        return 0
    
    errors = sum(1 for a, b in zip(original_words, recognized_words) if a != b)
    errors += abs(len(original_words) - len(recognized_words))
    
    return (errors / max_words) * 100

class OCRTest:
    
    def __init__(self):
        self.test_results = []
        self.test_count = 0
        self.passed_count = 0
    
    def test_simple_text(self):
        print("\n[TEST 1] Simple Text Recognition")
        print("-" * 50)
        
        original = "Hello World"
        recognized = "Hello Worid"
        
        similarity = calculate_similarity(original, recognized)
        cer = calculate_char_error_rate(original, recognized)
        
        print(f"Original:   {original}")
        print(f"Recognized: {recognized}")
        print(f"Similarity: {similarity:.2f}%")
        print(f"CER: {cer:.2f}%")
        
        self.test_count += 1
        if similarity > 90:
            self.passed_count += 1
            print("✓ PASSED")
        else:
            print("✗ FAILED")
    
    def test_number_recognition(self):
        print("\n[TEST 2] Number Recognition")
        print("-" * 50)
        
        original = "Phone: 123-456-7890"
        recognized = "Phone: 123-456-7890"
        
        similarity = calculate_similarity(original, recognized)
        cer = calculate_char_error_rate(original, recognized)
        
        print(f"Original:   {original}")
        print(f"Recognized: {recognized}")
        print(f"Similarity: {similarity:.2f}%")
        print(f"CER: {cer:.2f}%")
        
        self.test_count += 1
        if similarity == 100:
            self.passed_count += 1
            print("✓ PASSED")
        else:
            print("✗ FAILED")
    
    def test_mixed_content(self):
        print("\n[TEST 3] Mixed Content (Text + Numbers)")
        print("-" * 50)
        
        original = "Address: 123 Main Street, NYC 10001"
        recognized = "Address: 123 Main Street, NYC 10001"
        
        similarity = calculate_similarity(original, recognized)
        wer = calculate_word_error_rate(original, recognized)
        
        print(f"Original:   {original}")
        print(f"Recognized: {recognized}")
        print(f"Similarity: {similarity:.2f}%")
        print(f"WER: {wer:.2f}%")
        
        self.test_count += 1
        if similarity == 100:
            self.passed_count += 1
            print("✓ PASSED")
        else:
            print("✗ FAILED")
    
    def test_with_errors(self):
        print("\n[TEST 4] Recognition With Errors")
        print("-" * 50)
        
        original = "The quick brown fox jumps"
        recognized = "The quiCk brown f0x jumps"  # Missing 'ck', '0' instead of 'o'
        
        similarity = calculate_similarity(original, recognized)
        cer = calculate_char_error_rate(original, recognized)
        wer = calculate_word_error_rate(original, recognized)
        
        print(f"Original:   {original}")
        print(f"Recognized: {recognized}")
        print(f"Similarity: {similarity:.2f}%")
        print(f"CER: {cer:.2f}%")
        print(f"WER: {wer:.2f}%")
        
        self.test_count += 1
        if similarity > 70:
            self.passed_count += 1
            print("✓ PASSED")
        else:
            print("✗ FAILED")
    
    def test_special_characters(self):
        print("\n[TEST 5] Special Characters & Punctuation")
        print("-" * 50)
        
        original = "Email: test@example.com!"
        recognized = "Email test@example com"
        
        similarity = calculate_similarity(original, recognized)
        cer = calculate_char_error_rate(original, recognized)
        
        print(f"Original:   {original}")
        print(f"Recognized: {recognized}")
        print(f"Similarity: {similarity:.2f}%")
        print(f"CER: {cer:.2f}%")
        
        self.test_count += 1
        if similarity > 70:
            self.passed_count += 1
            print("✓ PASSED")
        else:
            print("✗ FAILED")
    
    def test_case_sensitivity(self):
        print("\n[TEST 6] Case Sensitivity")
        print("-" * 50)
        
        original = "Python PROGRAMMING"
        recognized = "python programming"
        
        similarity = calculate_similarity(original, recognized)
        
        print(f"Original:   {original}")
        print(f"Recognized: {recognized}")
        print(f"Similarity: {similarity:.2f}%")
        
        self.test_count += 1
        if similarity == 100:
            self.passed_count += 1
            print("✓ PASSED")
        else:
            print("✗ FAILED")
    
    def test_spacing_errors(self):
        print("\n[TEST 7] Spacing Errors")
        print("-" * 50)
        
        original = "Hello World Python"
        recognized = "HelloWorldPython"
        
        similarity = calculate_similarity(original, recognized)
        wer = calculate_word_error_rate(original, recognized)
        
        print(f"Original:   {original}")
        print(f"Recognized: {recognized}")
        print(f"Similarity: {similarity:.2f}%")
        print(f"WER: {wer:.2f}%")
        
        self.test_count += 1
        if similarity > 75:
            self.passed_count += 1
            print("✓ PASSED")
        else:
            print("✗ FAILED")
    
    def test_ocr_document(self):
        print("\n[TEST 8] Multi-line Document")
        print("-" * 50)
        
        original = """Invoice #2024001
Date: 2024-05-04
Total: 1,234.56
Thank you for your business"""
        
        recognized = """Invoice #2024001
Date: 2024-05-04
Total: 1,234.56
Thank you for your business"""
        
        similarity = calculate_similarity(original, recognized)
        
        print(f"Original Lines: {len(original.split(chr(10)))}")
        print(f"Recognized Lines: {len(recognized.split(chr(10)))}")
        print(f"Similarity: {similarity:.2f}%")
        
        self.test_count += 1
        if similarity > 95:
            self.passed_count += 1
            print("✓ PASSED")
        else:
            print("✗ FAILED")
    
    def run_all_tests(self):
        print("=" * 60)
        print("OCR QUALITY TEST SUITE")
        print("=" * 60)
        
        self.test_simple_text()
        self.test_number_recognition()
        self.test_mixed_content()
        self.test_with_errors()
        self.test_special_characters()
        self.test_case_sensitivity()
        self.test_spacing_errors()
        self.test_ocr_document()
        
        print("\n" + "=" * 60)
        print("TEST SUMMARY")
        print("=" * 60)
        print(f"Total Tests: {self.test_count}")
        print(f"Passed: {self.passed_count}")
        print(f"Failed: {self.test_count - self.passed_count}")
        print(f"Pass Rate: {(self.passed_count / self.test_count * 100):.1f}%")
        print("=" * 60)

def test_performance():
    print("\n" + "=" * 60)
    print("PERFORMANCE TEST")
    print("=" * 60)
    
    test_text = "The quick brown fox jumps over the lazy dog " * 100
    
    start = time.time()
    normalized = normalize_text(test_text)
    end = time.time()
    
    elapsed = end - start
    if elapsed == 0:
        elapsed = 0.000001
    
    print(f"Text length: {len(test_text)} characters")
    print(f"Normalized length: {len(normalized)} characters")
    print(f"Processing time: {elapsed * 1000:.4f} ms")
    print(f"Speed: {len(test_text) / elapsed:.0f} chars/sec")

if __name__ == "__main__":
    ocr_test = OCRTest()
    ocr_test.run_all_tests()
    
    test_performance()
    
    print("\n✓ All tests completed!")
