import React, { useState, useCallback } from 'react';
import { useDropzone } from 'react-dropzone';
import './ImageUpload.css';

const ImageUpload = ({ onSubmit, loading }) => {
  const [selectedImage, setSelectedImage] = useState(null);
  const [preview, setPreview] = useState(null);

  const onDrop = useCallback((acceptedFiles) => {
    const file = acceptedFiles[0];
    if (file) {
      setSelectedImage(file);
      setPreview(URL.createObjectURL(file));
    }
  }, []);

  const { getRootProps, getInputProps, isDragActive } = useDropzone({
    onDrop,
    accept: {
      'image/*': ['.jpeg', '.jpg', '.png', '.gif', '.bmp']
    },
    multiple: false
  });

  const handleSubmit = (e) => {
    e.preventDefault();
    if (selectedImage) {
      onSubmit({ image: selectedImage });
    }
  };

  const clearImage = () => {
    setSelectedImage(null);
    setPreview(null);
  };

  return (
    <div className="image-upload">
      <h2>Upload Question Image</h2>
      
      {!preview ? (
        <div {...getRootProps()} className={`dropzone ${isDragActive ? 'active' : ''}`}>
          <input {...getInputProps()} />
          <div className="dropzone-content">
            <span className="icon">📁</span>
            {isDragActive ? (
              <p>Drop the image here...</p>
            ) : (
              <>
                <p>Drag & drop an image here, or click to select</p>
                <p className="hint">Supports: JPG, PNG, GIF, BMP</p>
              </>
            )}
          </div>
        </div>
      ) : (
        <div className="preview-container">
          <img src={preview} alt="Preview" className="image-preview" />
          <div className="preview-actions">
            <button type="button" onClick={clearImage} className="btn-secondary">
              ❌ Remove
            </button>
            <button
              onClick={handleSubmit}
              disabled={loading}
              className="btn-primary"
            >
              {loading ? '⏳ Processing...' : '🔍 Solve Question'}
            </button>
          </div>
        </div>
      )}
    </div>
  );
};

export default ImageUpload;
